#!/usr/bin/env python3
"""Apply curated BPMN-DI layouts for the current four Einkauf diagrams.

The script changes only BPMN-DI bounds and waypoints in the separate
layout XML files. The process model, BPMN element ids and sequence flows stay
unchanged.
"""
from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path


BPMN = "http://www.omg.org/spec/BPMN/20100524/MODEL"
BPMNDI = "http://www.omg.org/spec/BPMN/20100524/DI"
DC = "http://www.omg.org/spec/DD/20100524/DC"
DI = "http://www.omg.org/spec/DD/20100524/DI"

ET.register_namespace("", BPMN)
ET.register_namespace("bpmndi", BPMNDI)
ET.register_namespace("dc", DC)
ET.register_namespace("di", DI)


def q(ns: str, tag: str) -> str:
    return f"{{{ns}}}{tag}"


TASK = (260, 100)
EVENT = (44, 44)
GATEWAY = (60, 60)


LAYOUTS: dict[str, dict[str, tuple[int, int, int, int]]] = {
    "MW-001-planungslauf-durchfuehren-layout.bpmn": {
        "start": (80, 238, *EVENT),
        "t1": (240, 210, 220, 90),
        "t2": (520, 210, 220, 90),
        "t3": (800, 210, 220, 90),
        "gw1": (1080, 225, *GATEWAY),
        "t4": (1240, 130, 220, 90),
        "t5": (1520, 130, 220, 90),
        "end_ok": (1800, 153, *EVENT),
        "t6": (1240, 490, 220, 90),
        "t7": (1520, 490, 220, 90),
        "t8": (1800, 490, 220, 90),
        "end_error": (2080, 513, *EVENT),
    },
    "EK-001-bestellvorschlag-generieren-layout.bpmn": {
        "start": (80, 238, *EVENT),
        "t1": (240, 210, 220, 90),
        "t2": (520, 210, 220, 90),
        "t3": (800, 210, 220, 90),
        "gw1": (1080, 225, *GATEWAY),
        "t4": (1240, 390, 220, 90),
        "t5": (1520, 390, 220, 90),
        "end_ok": (1800, 413, *EVENT),
        "end_skip": (1240, 93, *EVENT),
    },
    "EK-002-bedarfe-verteilen-layout.bpmn": {
        "start": (80, 238, *EVENT),
        "t1": (240, 210, 220, 90),
        "t2": (520, 210, 220, 90),
        "gw1": (800, 225, *GATEWAY),
        "t3": (960, 210, 240, 90),
        "t4": (1240, 210, 240, 90),
        "t5": (1520, 210, 240, 90),
        "end_ok": (1840, 238, *EVENT),
        "t6": (960, 500, 240, 90),
        "end_absence": (1300, 523, *EVENT),
    },
    "EK-003-einkaufsmenge-festlegen-layout.bpmn": {
        "start": (80, 238, *EVENT),
        "t1": (240, 210, 220, 90),
        "t2": (500, 210, 220, 90),
        "t3": (760, 210, 220, 90),
        "gw1": (1020, 225, *GATEWAY),
        "t5": (1020, 520, 220, 90),
        "t4": (1240, 210, 220, 90),
        "gw2": (1500, 225, *GATEWAY),
        "t6": (1500, 520, 220, 90),
        "gw3": (1740, 225, *GATEWAY),
        "t7": (1740, 520, 220, 90),
        "end_ok": (2020, 238, *EVENT),
    },
    "EK-004-anfragen-erstellen-und-versenden-layout.bpmn": {
        "start": (80, 138, *EVENT),
        "t1": (240, 110, 220, 90),
        "gw1": (520, 125, *GATEWAY),
        "end_no_request": (560, 35, *EVENT),
        "t3": (700, 350, 220, 90),
        "gw2": (980, 365, *GATEWAY),
        "t4": (960, 520, 220, 90),
        "gw3": (1240, 365, *GATEWAY),
        "t5": (1220, 110, 220, 90),
        "gw4": (1500, 125, *GATEWAY),
        "t6a": (1680, 110, 220, 90),
        "t7a": (1980, 110, 220, 90),
        "t6": (1680, 350, 220, 90),
        "t7": (1980, 350, 220, 90),
        "t8": (2280, 350, 220, 90),
        "end_ok": (2580, 373, *EVENT),
        "t7b": (1980, 700, 220, 90),
    },
    "EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.bpmn": {
        "start": (80, 198, *EVENT),
        "t0": (240, 170, 220, 90),
        "t1": (520, 170, 220, 90),
        "gw1": (800, 185, *GATEWAY),
        "gw1b": (800, 430, *GATEWAY),
        "end_wait": (1080, 348, *EVENT),
        "end_reminder": (1080, 548, *EVENT),
        "t1b": (980, 170, 220, 90),
        "t2": (1260, 170, 220, 90),
        "t3": (1540, 170, 220, 90),
        "gw2": (1820, 185, *GATEWAY),
        "gw3": (1820, 430, *GATEWAY),
        "t4": (2020, 415, 220, 90),
        "t5": (2300, 415, 220, 90),
        "gw4": (2580, 185, *GATEWAY),
        "t6": (2760, 170, 220, 90),
        "gw5": (3040, 185, *GATEWAY),
        "t7": (3040, 430, 220, 90),
        "t8": (3320, 170, 220, 90),
        "end_ok": (3620, 198, *EVENT),
    },
    "EK-006-bestellung-erzeugen-und-ausloesen-layout.bpmn": {
        "start": (80, 158, *EVENT),
        "t1": (240, 130, 220, 90),
        "t2": (520, 130, 220, 90),
        "gw1": (800, 145, *GATEWAY),
        "t3": (980, 80, 220, 90),
        "t4": (980, 250, 220, 90),
        "gw2": (1260, 145, *GATEWAY),
        "t5": (1260, 360, 220, 90),
        "t6": (1540, 130, 240, 90),
        "gw3": (1840, 145, *GATEWAY),
        "t6a": (1840, 360, 240, 90),
        "gw4": (2140, 145, *GATEWAY),
        "t7": (2140, 560, 260, 90),
        "gw5": (2480, 575, *GATEWAY),
        "end_wait": (2780, 583, *EVENT),
        "t8": (2780, 130, 220, 90),
        "end_ok": (3060, 153, *EVENT),
    },
    "EK-007-sonderbestellung-durchfuehren-layout.bpmn": {
        "start": (80, 158, *EVENT),
        "t1": (220, 130, 220, 90),
        "t2": (480, 130, 220, 90),
        "gw1": (740, 145, *GATEWAY),
        "t3": (720, 350, 220, 90),
        "end_clarify": (1010, 373, *EVENT),
        "t4": (920, 130, 220, 90),
        "gw2": (1180, 145, *GATEWAY),
        "t5": (1160, 350, 220, 90),
        "t6": (1180, 560, 220, 90),
        "t7": (1440, 560, 220, 90),
        "t8": (1440, 760, 220, 90),
        "t9": (1700, 760, 220, 90),
        "end_ok": (2000, 783, *EVENT),
    },
    "EK-008-auftragsbestaetigung-pflegen-layout.bpmn": {
        "start": (80, 178, *EVENT),
        "t1": (220, 150, 220, 90),
        "t2": (480, 150, 220, 90),
        "gw1": (740, 165, *GATEWAY),
        "t3": (980, 150, 220, 90),
        "end_ok": (1260, 173, *EVENT),
        "gw2": (720, 380, *GATEWAY),
        "t4": (880, 560, 320, 100),
        "t5": (600, 590, 220, 90),
        "t6": (1180, 820, 220, 90),
        "gw4": (1440, 835, *GATEWAY),
        "t7": (1660, 700, 220, 90),
        "end_adjust": (1940, 723, *EVENT),
        "t8": (1660, 900, 220, 90),
        "end_storno": (1940, 923, *EVENT),
        "t9": (1660, 1100, 220, 90),
        "end_clarify": (1940, 1123, *EVENT),
    },
    "EK-009-ab-anmahnungen-versenden-layout.bpmn": {
        "start": (80, 178, *EVENT),
        "t1": (220, 150, 220, 90),
        "t2": (500, 150, 240, 90),
        "gw1": (800, 165, *GATEWAY),
        "t3": (980, 150, 240, 90),
        "gw2": (1280, 165, *GATEWAY),
        "end_follow1": (1580, 118, *EVENT),
        "end_none": (980, 340, *EVENT),
        "t4": (1260, 560, 240, 90),
        "gw3": (1560, 575, *GATEWAY),
        "end_follow2": (1760, 508, *EVENT),
        "t5": (1760, 700, 220, 90),
        "end_call": (2060, 723, *EVENT),
    },
    "EK-010-lieferanmahnungen-versenden-layout.bpmn": {
        "start": (80, 178, *EVENT),
        "t1": (220, 150, 240, 90),
        "t2": (500, 150, 240, 90),
        "gw1": (780, 165, *GATEWAY),
        "t3": (940, 150, 240, 90),
        "gw2": (1240, 165, *GATEWAY),
        "t4": (1500, 120, 240, 90),
        "end_ek008a": (1820, 143, *EVENT),
        "end_none": (900, 360, *EVENT),
        "t5": (1240, 500, 240, 90),
        "gw3": (1540, 515, *GATEWAY),
        "t6": (1740, 500, 220, 90),
        "gw4": (2040, 515, *GATEWAY),
        "t7": (2160, 630, 240, 90),
        "t8": (2160, 820, 240, 90),
        "gw5": (2460, 835, *GATEWAY),
        "t9": (2640, 760, 260, 90),
        "t10": (2640, 920, 260, 90),
        "t11": (2640, 1080, 260, 90),
        "t12": (2640, 1240, 260, 90),
        "t13": (3040, 1000, 300, 110),
        "end_fm": (3440, 1033, *EVENT),
        "end_phone": (2320, 543, *EVENT),
    },
    "EK-011-angebots-anmahnungen-versenden-layout.bpmn": {
        "start": (80, 178, *EVENT),
        "t1": (220, 150, 220, 90),
        "gw1": (490, 165, *GATEWAY),
        "end_wait": (650, 68, *EVENT),
        "t2": (670, 150, 220, 90),
        "gw2": (940, 165, *GATEWAY),
        "end_ordered_before": (1100, 68, *EVENT),
        "t3": (1110, 150, 240, 90),
        "gw3": (1400, 165, *GATEWAY),
        "t4": (1580, 70, 220, 90),
        "t5": (1580, 270, 220, 90),
        "t6": (1580, 520, 220, 90),
        "t7": (1580, 830, 240, 90),
        "t8": (1960, 270, 240, 90),
        "gw4": (1960, 520, *GATEWAY),
        "end_offer": (2240, 258, *EVENT),
        "end_ordered": (2240, 458, *EVENT),
        "t10": (2240, 650, 250, 90),
        "end_supplier_block": (2343, 808, *EVENT),
    },
    "EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren-layout.bpmn": {
        "start": (80, 178, *EVENT),
        "t1": (220, 150, 250, 90),
        "t2": (520, 150, 270, 90),
        "t3": (840, 150, 270, 90),
        "t4": (1160, 410, 250, 90),
        "gw1": (1480, 425, *GATEWAY),
        "end_ok": (1800, 433, *EVENT),
        "t5": (1640, 600, 270, 90),
        "t7": (1640, 790, 270, 90),
        "t6": (1980, 950, 280, 90),
        "end_storno": (2320, 973, *EVENT),
        "t8": (1980, 1130, 280, 90),
        "end_zusatz": (2320, 1153, *EVENT),
        "t9": (1640, 1330, 270, 90),
        "t10": (1980, 1330, 280, 90),
        "t11": (2320, 1330, 260, 90),
        "end_shift": (2640, 1353, *EVENT),
    },
    "EK-015-angebotspreise-erfassen-layout.bpmn": {
        "start": (80, 168, *EVENT),
        "t1": (220, 140, 230, 90),
        "gw1": (510, 155, *GATEWAY),
        "t3": (690, 140, 240, 90),
        "t4": (980, 520, 260, 90),
        "gw3": (1320, 535, *GATEWAY),
        "t9": (1600, 140, 240, 90),
        "gw4": (1900, 155, *GATEWAY),
        "t10": (1800, 940, 270, 90),
        "t4_retry": (2120, 520, 270, 90),
        "t5": (650, 330, 230, 90),
        "gw2": (930, 345, *GATEWAY),
        "t6": (1100, 260, 250, 90),
        "t7": (1420, 330, 250, 90),
        "end_import": (1500, 543, *EVENT),
        "end_retry": (2460, 543, *EVENT),
        "end_manual": (1760, 353, *EVENT),
        "start_alt": (80, 443, *EVENT),
        "t8": (220, 420, 240, 90),
        "end_old": (510, 443, *EVENT),
    },
    "PRJ-001-projektablauf-bpmn-layout.bpmn": {
        "start": (150, 108, *EVENT),
        "t1": (310, 80, 240, 100),
        "t2": (620, 260, 240, 100),
        "t3": (900, 260, 260, 100),
        "t4": (1200, 260, 240, 100),
        "gw1": (1480, 280, *GATEWAY),
        "t5": (1600, 420, 240, 100),
        "t6": (1670, 260, 240, 100),
        "t7": (1950, 260, 240, 100),
        "t8": (2230, 260, 240, 100),
        "t9": (2230, 620, 240, 100),
        "gw2": (2520, 640, *GATEWAY),
        "t10": (2700, 760, 240, 100),
        "t9b": (2980, 760, 240, 100),
        "t11": (2980, 400, 240, 100),
        "t12": (3260, 400, 260, 100),
        "end_ok": (3600, 428, *EVENT),
    },
}


LABELS: dict[str, dict[str, tuple[int, int, int, int]]] = {
    "MW-001-planungslauf-durchfuehren-layout.bpmn": {
        "start": (15, 290, 170, 48),
        "gw1": (980, 295, 230, 40),
        "end_ok": (1725, 205, 190, 48),
        "end_error": (1990, 565, 190, 48),
    },
    "EK-001-bestellvorschlag-generieren-layout.bpmn": {
        "start": (15, 290, 190, 58),
        "gw1": (940, 295, 300, 48),
        "end_ok": (1715, 465, 210, 48),
        "end_skip": (1140, 145, 230, 56),
    },
    "EK-002-bedarfe-verteilen-layout.bpmn": {
        "start": (15, 290, 190, 44),
        "gw1": (710, 295, 220, 40),
        "end_ok": (1760, 290, 220, 44),
        "end_absence": (1210, 575, 250, 44),
    },
    "EK-003-einkaufsmenge-festlegen-layout.bpmn": {
        "start": (15, 290, 190, 44),
        "gw1": (930, 295, 220, 40),
        "gw2": (1410, 295, 220, 40),
        "gw3": (1650, 295, 220, 44),
        "end_ok": (1920, 290, 220, 44),
    },
    "EK-004-anfragen-erstellen-und-versenden-layout.bpmn": {
        "start": (15, 190, 180, 56),
        "gw1": (430, 195, 250, 48),
        "end_no_request": (465, 85, 225, 56),
        "gw2": (868, 435, 285, 56),
        "gw3": (1110, 435, 325, 64),
        "gw4": (1398, 195, 265, 56),
        "end_ok": (2470, 425, 230, 48),
    },
    "EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.bpmn": {
        "start": (10, 250, 210, 56),
        "gw1": (690, 255, 280, 56),
        "gw1b": (670, 500, 320, 56),
        "end_wait": (990, 400, 240, 48),
        "end_reminder": (965, 600, 290, 56),
        "gw2": (1690, 255, 300, 56),
        "gw3": (1690, 500, 300, 56),
        "gw4": (2445, 255, 320, 56),
        "gw5": (2935, 255, 260, 48),
        "end_ok": (3525, 250, 260, 48),
    },
    "EK-006-bestellung-erzeugen-und-ausloesen-layout.bpmn": {
        "start": (15, 210, 210, 56),
        "gw1": (700, 215, 250, 48),
        "gw2": (1165, 215, 250, 48),
        "gw3": (1740, 215, 260, 48),
        "gw4": (2025, 215, 285, 56),
        "gw5": (2380, 645, 250, 48),
        "end_wait": (2670, 635, 255, 56),
        "end_ok": (2970, 205, 210, 48),
    },
    "EK-007-sonderbestellung-durchfuehren-layout.bpmn": {
        "start": (10, 210, 235, 56),
        "gw1": (625, 215, 275, 48),
        "end_clarify": (895, 425, 315, 64),
        "gw2": (1075, 215, 270, 48),
        "end_ok": (1900, 835, 290, 56),
    },
    "EK-008-auftragsbestaetigung-pflegen-layout.bpmn": {
        "start": (30, 230, 165, 44),
        "gw1": (625, 235, 245, 48),
        "end_ok": (1180, 225, 210, 44),
        "gw2": (610, 450, 245, 48),
        "end_adjust": (1845, 765, 245, 44),
        "end_storno": (1845, 965, 245, 44),
        "end_clarify": (1830, 1165, 280, 44),
    },
    "EK-009-ab-anmahnungen-versenden-layout.bpmn": {
        "start": (30, 230, 170, 44),
        "gw1": (690, 235, 280, 48),
        "end_none": (875, 392, 260, 44),
        "gw2": (1185, 235, 250, 44),
        "end_follow1": (1480, 70, 245, 44),
        "gw3": (1435, 645, 310, 52),
        "end_follow2": (1660, 560, 245, 44),
        "end_call": (1950, 775, 250, 44),
    },
    "EK-010-lieferanmahnungen-versenden-layout.bpmn": {
        "start": (30, 230, 180, 44),
        "gw1": (665, 235, 285, 48),
        "end_none": (790, 412, 270, 44),
        "gw2": (1140, 235, 250, 44),
        "end_ek008a": (1720, 195, 260, 44),
        "gw3": (1415, 585, 320, 52),
        "gw4": (1915, 585, 305, 52),
        "gw5": (2360, 905, 260, 48),
        "end_fm": (3310, 1085, 300, 44),
        "end_phone": (2200, 595, 260, 44),
    },
    "EK-011-angebots-anmahnungen-versenden-layout.bpmn": {
        "start": (25, 230, 190, 44),
        "gw1": (355, 235, 300, 48),
        "end_wait": (540, 120, 270, 52),
        "gw2": (820, 235, 300, 48),
        "end_ordered_before": (975, 120, 300, 52),
        "gw3": (1265, 235, 330, 52),
        "gw4": (1805, 590, 370, 58),
        "end_offer": (2135, 310, 260, 44),
        "end_ordered": (2135, 510, 260, 44),
        "end_supplier_block": (2170, 860, 390, 52),
    },
    "EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren-layout.bpmn": {
        "start": (20, 230, 190, 44),
        "gw1": (1340, 500, 330, 52),
        "end_ok": (1690, 485, 285, 44),
        "end_storno": (2215, 1025, 255, 44),
        "end_zusatz": (2215, 1205, 255, 44),
        "end_shift": (2525, 1405, 270, 44),
    },
    "EK-015-angebotspreise-erfassen-layout.bpmn": {
        "start": (20, 220, 190, 44),
        "gw1": (410, 225, 260, 48),
        "gw3": (1210, 605, 280, 48),
        "gw4": (1785, 225, 290, 48),
        "gw2": (815, 415, 290, 48),
        "end_import": (1400, 595, 305, 44),
        "end_retry": (2360, 595, 330, 44),
        "end_manual": (1660, 405, 305, 44),
        "start_alt": (15, 495, 190, 44),
        "end_old": (420, 495, 250, 44),
    },
    "PRJ-001-projektablauf-bpmn-layout.bpmn": {
        "start": (95, 160, 170, 48),
        "gw1": (1380, 350, 260, 56),
        "gw2": (2430, 710, 260, 56),
        "end_ok": (3500, 480, 235, 56),
    },
}


LANES: dict[str, dict[str, tuple[int, int, int, int]]] = {
    "EK-004-anfragen-erstellen-und-versenden-layout.bpmn": {
        "Lane_Einkaeufer": (30, 40, 2700, 260),
        "Lane_Systemroutine": (30, 300, 2700, 330),
        "Lane_ERP_Verantwortlicher": (30, 630, 2700, 240),
    },
    "EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.bpmn": {
        "Lane_Einkaeufer": (30, 40, 3800, 700),
    },
    "EK-006-bestellung-erzeugen-und-ausloesen-layout.bpmn": {
        "Lane_Einkaeufer": (30, 40, 1940, 470),
        "Lane_Einkaufsleiter_Geschaeftsleitung": (30, 510, 2960, 260),
        "Lane_Systemroutine": (1970, 40, 1240, 260),
    },
    "EK-007-sonderbestellung-durchfuehren-layout.bpmn": {
        "Lane_Einkaeuferin_Sonderbestellungen": (30, 40, 2180, 910),
    },
    "EK-008-auftragsbestaetigung-pflegen-layout.bpmn": {
        "Lane_Einkaeuferin_AB_Pflege": (30, 40, 1380, 700),
        "Lane_Verantwortlicher_Einkaeufer": (30, 740, 2080, 520),
    },
    "EK-009-ab-anmahnungen-versenden-layout.bpmn": {
        "Lane_Einkaeuferin_AB_Anmahnungen": (30, 40, 2180, 850),
    },
    "EK-010-lieferanmahnungen-versenden-layout.bpmn": {
        "Lane_Einkaeuferin_Lieferanmahnungen": (30, 40, 3600, 730),
        "Lane_Verantwortlicher_Einkaeufer": (30, 770, 3600, 640),
    },
    "EK-011-angebots-anmahnungen-versenden-layout.bpmn": {
        "Lane_Einkauf": (30, 40, 2580, 740),
        "Lane_Navision_Anfrage_Routine": (30, 780, 2580, 200),
    },
    "EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren-layout.bpmn": {
        "Lane_Einkaeuferin": (30, 40, 2860, 330),
        "Lane_Fehlteilemeeting_Leitungskreis": (30, 370, 2860, 210),
        "Lane_Einkaeuferin_Einkauf": (30, 580, 2860, 180),
        "Lane_Einkaufsleiter": (30, 760, 2860, 170),
        "Lane_Materialwirtschaft_System": (30, 930, 2860, 320),
        "Lane_Produktion_Projektleitung": (30, 1250, 2860, 250),
    },
    "EK-015-angebotspreise-erfassen-layout.bpmn": {
        "Lane_Angebotsbearbeitung_Einkauf": (30, 40, 3070, 490),
        "Lane_Import_Routine_Navision": (30, 530, 3070, 170),
        "Lane_ERP_Verantwortlicher": (30, 700, 3070, 420),
    },
    "PRJ-001-projektablauf-bpmn-layout.bpmn": {
        "Lane_Thomas_Fachbereich": (30, 40, 3700, 180),
        "Lane_Codex_Projektlogik": (30, 220, 3700, 340),
        "Lane_BPMN_Optikpruefung": (30, 560, 3700, 360),
    },
}

CUSTOM_EDGES: dict[str, dict[str, list[tuple[int, int]]]] = {
    "EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.bpmn": {
        "f4": [(830, 245), (830, 430)],
        "f5": [(860, 215), (980, 215)],
        "f5a": [(860, 460), (960, 460), (960, 370), (1080, 370)],
        "f5b": [(860, 460), (960, 460), (960, 570), (1080, 570)],
        "f7": [(1880, 215), (2580, 215)],
        "f8": [(1850, 245), (1850, 430)],
        "f10": [(1880, 460), (2588, 223)],
        "f12": [(2520, 460), (2610, 245)],
        "f13": [(2640, 215), (2760, 215)],
        "f14": [(2640, 215), (2760, 215)],
        "f17": [(3070, 245), (3070, 430)],
        "f18": [(3260, 475), (3430, 475), (3430, 260)],
    },
    "EK-006-bestellung-erzeugen-und-ausloesen-layout.bpmn": {
        "f4": [(855, 170), (980, 125)],
        "f5": [(844, 191), (980, 295)],
        "f6": [(1200, 125), (1290, 145)],
        "f7": [(1200, 295), (1290, 205)],
        "f8": [(1290, 205), (1290, 360)],
        "f10": [(1480, 405), (1660, 405), (1660, 220)],
        "f12": [(1870, 205), (1870, 360)],
        "f13": [(2080, 405), (2170, 205)],
        "f14": [(1900, 175), (2140, 175)],
        "f15": [(2170, 205), (2170, 560)],
        "f16": [(2200, 175), (2780, 175)],
        "f17": [(2400, 605), (2480, 605)],
        "f18": [(2510, 575), (2890, 520), (2890, 220)],
        "f19": [(2540, 605), (2780, 605)],
    },
    "EK-007-sonderbestellung-durchfuehren-layout.bpmn": {
        "f4": [(770, 205), (770, 310), (830, 310), (830, 350)],
        "f5": [(940, 395), (1010, 395)],
        "f6": [(800, 175), (920, 175)],
        "f8": [(1210, 205), (1210, 350)],
        "f9": [(1270, 440), (1270, 560)],
        "f10": [(1240, 175), (1450, 175), (1450, 520), (1290, 520), (1290, 560)],
        "f11": [(1400, 605), (1440, 605)],
        "f12": [(1550, 650), (1550, 760)],
        "f13": [(1660, 805), (1700, 805)],
        "f14": [(1920, 805), (2000, 805)],
    },
    "EK-008-auftragsbestaetigung-pflegen-layout.bpmn": {
        "f4": [(800, 195), (980, 195)],
        "f5": [(1200, 195), (1260, 195)],
        "f6": [(770, 225), (770, 350), (750, 350), (750, 380)],
        "f7": [(780, 410), (1040, 410), (1040, 560)],
        "f8": [(750, 440), (750, 590)],
        "f9": [(1040, 660), (1040, 750), (1180, 865)],
        "f10": [(710, 680), (710, 730), (1000, 730), (1000, 865), (1180, 865)],
        "f11": [(1400, 865), (1440, 865)],
        "f12": [(1500, 865), (1560, 745), (1660, 745)],
        "f13": [(1880, 745), (1940, 745)],
        "f14": [(1500, 865), (1560, 945), (1660, 945)],
        "f15": [(1880, 945), (1940, 945)],
        "f16": [(1470, 895), (1470, 1145), (1660, 1145)],
        "f17": [(1880, 1145), (1940, 1145)],
    },
    "EK-009-ab-anmahnungen-versenden-layout.bpmn": {
        "f2": [(440, 195), (500, 195)],
        "f3": [(740, 195), (800, 195)],
        "f4": [(860, 195), (980, 195)],
        "f5": [(1220, 195), (1280, 195)],
        "f6": [(830, 225), (830, 362), (980, 362)],
        "f7": [(1340, 195), (1450, 195), (1450, 140), (1580, 140)],
        "f8": [(1310, 225), (1310, 560)],
        "f9": [(1500, 605), (1560, 605)],
        "f10": [(1620, 605), (1680, 605), (1680, 530), (1760, 530)],
        "f11": [(1590, 635), (1590, 745), (1760, 745)],
        "f12": [(1980, 745), (2060, 745)],
    },
    "EK-010-lieferanmahnungen-versenden-layout.bpmn": {
        "f2": [(460, 195), (500, 195)],
        "f3": [(740, 195), (780, 195)],
        "f4": [(840, 195), (940, 195)],
        "f5": [(810, 225), (810, 382), (900, 382)],
        "f6": [(1180, 195), (1240, 195)],
        "f7": [(1300, 195), (1420, 195), (1420, 165), (1500, 165)],
        "f8": [(1740, 165), (1820, 165)],
        "f9": [(1270, 225), (1270, 500)],
        "f10": [(1480, 545), (1540, 545)],
        "f11": [(1570, 515), (1570, 350), (1620, 350), (1620, 210)],
        "f12": [(1600, 545), (1740, 545)],
        "f13": [(1960, 545), (2040, 545)],
        "f14": [(2070, 575), (2070, 675), (2160, 675)],
        "f15": [(2280, 720), (2280, 820)],
        "f16": [(2100, 545), (2320, 565)],
        "f17": [(2400, 865), (2460, 865)],
        "f18": [(2520, 865), (2580, 865), (2580, 805), (2640, 805)],
        "f19": [(2900, 805), (2980, 805), (2980, 1040), (3040, 1040)],
        "f20": [(2520, 865), (2580, 865), (2580, 965), (2640, 965)],
        "f21": [(2900, 965), (2980, 965), (2980, 1040), (3040, 1040)],
        "f22": [(2490, 895), (2490, 1125), (2640, 1125)],
        "f23": [(2900, 1125), (2980, 1125), (2980, 1070), (3040, 1070)],
        "f24": [(2460, 865), (2460, 1285), (2640, 1285)],
        "f25": [(2900, 1285), (2980, 1285), (2980, 1070), (3040, 1070)],
        "f26": [(3340, 1055), (3440, 1055)],
    },
    "EK-011-angebots-anmahnungen-versenden-layout.bpmn": {
        "f2": [(440, 195), (490, 195)],
        "f3": [(520, 165), (520, 90), (650, 90)],
        "f4": [(550, 195), (670, 195)],
        "f5": [(890, 195), (940, 195)],
        "f6": [(970, 165), (970, 90), (1100, 90)],
        "f7": [(1000, 195), (1110, 195)],
        "f8": [(1350, 195), (1400, 195)],
        "f9": [(1460, 195), (1510, 195), (1510, 115), (1580, 115)],
        "f10": [(1800, 115), (1900, 115), (1900, 315), (1960, 315)],
        "f11": [(1430, 225), (1430, 315), (1580, 315)],
        "f12": [(1800, 315), (1960, 315)],
        "f13": [(1430, 225), (1430, 565), (1580, 565)],
        "f14": [(1700, 610), (1700, 830)],
        "f15": [(1820, 875), (1900, 875), (1900, 315), (1960, 315)],
        "f16": [(2080, 360), (2080, 470), (1990, 470), (1990, 520)],
        "f17": [(2020, 550), (2220, 550), (2220, 280), (2240, 280)],
        "f18": [(2020, 550), (2180, 550), (2180, 480), (2240, 480)],
        "f19": [(2020, 550), (2180, 550), (2180, 695), (2240, 695)],
        "f20": [(2365, 740), (2365, 808)],
    },
    "EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren-layout.bpmn": {
        "f2": [(470, 195), (520, 195)],
        "f3": [(790, 195), (840, 195)],
        "f4": [(1110, 195), (1140, 195), (1140, 455), (1160, 455)],
        "f5": [(1410, 455), (1480, 455)],
        "f6": [(1510, 485), (1510, 645), (1640, 645)],
        "f7": [(1910, 645), (1930, 645), (1930, 995), (1980, 995)],
        "f8": [(2260, 995), (2320, 995)],
        "f9": [(1540, 455), (1580, 455), (1580, 835), (1640, 835)],
        "f10": [(1910, 835), (1960, 835), (1960, 1175), (1980, 1175)],
        "f11": [(2260, 1175), (2320, 1175)],
        "f12": [(1510, 485), (1510, 1375), (1640, 1375)],
        "f13": [(1910, 1375), (1980, 1375)],
        "f14": [(2260, 1375), (2320, 1375)],
        "f15": [(2580, 1375), (2640, 1375)],
        "f16": [(1540, 455), (1800, 455)],
    },
    "EK-015-angebotspreise-erfassen-layout.bpmn": {
        "f2": [(450, 185), (510, 185)],
        "f3": [(570, 185), (690, 185)],
        "f4": [(930, 185), (905, 185), (905, 500), (1005, 500), (1005, 520)],
        "f5": [(1240, 565), (1320, 565)],
        "f6": [(1380, 565), (1500, 565)],
        "f7": [(1350, 535), (1840, 535), (1840, 185)],
        "f8": [(1840, 185), (1900, 185)],
        "f9": [(1960, 185), (2040, 185), (2040, 565), (2120, 565)],
        "f10": [(1930, 215), (1930, 940)],
        "f11": [(2070, 985), (2080, 985), (2080, 565), (2120, 565)],
        "f12": [(540, 215), (540, 295), (620, 295), (620, 350), (650, 350)],
        "f13": [(570, 185), (610, 185), (610, 400), (650, 400)],
        "f14": [(880, 375), (880, 250), (960, 250), (960, 345)],
        "f15": [(960, 345), (960, 305), (1100, 305)],
        "f16": [(990, 375), (990, 460), (1545, 460), (1545, 420)],
        "f17": [(1350, 305), (1390, 305), (1390, 375), (1420, 375)],
        "f18": [(1670, 375), (1760, 375)],
        "f20": [(460, 465), (510, 465)],
        "f21": [(2390, 565), (2460, 565)],
    },
    "PRJ-001-projektablauf-bpmn-layout.bpmn": {
        "f7": [(1510, 340), (1510, 470), (1600, 470)],
        "f8": [(1840, 470), (1910, 470), (1910, 360)],
        "f11": [(2350, 360), (2350, 620)],
        "f13": [(2580, 670), (2980, 450)],
        "f14": [(2550, 700), (2550, 810), (2700, 810)],
        "f15b": [(3100, 760), (3100, 500)],
    },
}


def center_left(bounds: tuple[int, int, int, int]) -> tuple[int, int]:
    x, y, _w, h = bounds
    return x, y + h // 2


def center_right(bounds: tuple[int, int, int, int]) -> tuple[int, int]:
    x, y, w, h = bounds
    return x + w, y + h // 2


def center(bounds: tuple[int, int, int, int]) -> tuple[float, float]:
    x, y, w, h = bounds
    return x + w / 2.0, y + h / 2.0


def element_kind(element_id: str) -> str:
    if element_id.startswith(("start", "end")):
        return "event"
    if element_id.startswith("gw"):
        return "gateway"
    return "task"


def connection_point(
    element_id: str,
    source: tuple[int, int, int, int],
    target: tuple[int, int, int, int],
    *,
    at_source: bool,
) -> tuple[int, int]:
    sx, sy = center(source)
    tx, ty = center(target)
    dx = tx - sx
    dy = ty - sy
    if abs(dx) < 1e-9 and abs(dy) < 1e-9:
        return int(round(sx)), int(round(sy))

    bounds = source if at_source else target
    cx, cy = center(bounds)
    _x, _y, w, h = bounds
    ux = dx / (dx * dx + dy * dy) ** 0.5
    uy = dy / (dx * dx + dy * dy) ** 0.5
    if not at_source:
        dx = -dx
        dy = -dy

    kind = element_kind(element_id)
    if kind == "event":
        ux = dx / (dx * dx + dy * dy) ** 0.5
        uy = dy / (dx * dx + dy * dy) ** 0.5
        radius = min(w, h) / 2.0
        px = cx + ux * radius
        py = cy + uy * radius
        return int(round(px)), int(round(py))

    if kind == "gateway":
        denom = abs(dx) / (w / 2.0) + abs(dy) / (h / 2.0)
        if denom < 1e-9:
            return int(round(cx)), int(round(cy))
        scale = 1.0 / denom
        px = cx + dx * scale
        py = cy + dy * scale
        return int(round(px)), int(round(py))

    half_w = w / 2.0
    half_h = h / 2.0
    scale_x = half_w / abs(dx) if abs(dx) > 1e-9 else float("inf")
    scale_y = half_h / abs(dy) if abs(dy) > 1e-9 else float("inf")
    scale = min(scale_x, scale_y)
    px = cx + dx * scale
    py = cy + dy * scale
    return int(round(px)), int(round(py))


def edge_points(
    source_id: str,
    source: tuple[int, int, int, int],
    target_id: str,
    target: tuple[int, int, int, int],
) -> list[tuple[int, int]]:
    return [
        connection_point(source_id, source, target, at_source=True),
        connection_point(target_id, source, target, at_source=False),
    ]


def ensure_label(shape: ET.Element, bounds_tuple: tuple[int, int, int, int]) -> None:
    label = None
    for child in shape:
        if child.tag == q(BPMNDI, "BPMNLabel"):
            label = child
            break
    if label is None:
        label = ET.SubElement(shape, q(BPMNDI, "BPMNLabel"))
    bounds = None
    for child in label:
        if child.tag == q(DC, "Bounds"):
            bounds = child
            break
    if bounds is None:
        bounds = ET.SubElement(label, q(DC, "Bounds"))
    x, y, w, h = bounds_tuple
    bounds.attrib.update({"x": str(x), "y": str(y), "width": str(w), "height": str(h)})


def lane_bounds(node_bounds: dict[str, tuple[int, int, int, int]]) -> tuple[int, int, int, int]:
    min_x = min(x for x, _y, _w, _h in node_bounds.values()) - 70
    min_y = min(y for _x, y, _w, _h in node_bounds.values()) - 70
    max_x = max(x + w for x, _y, w, _h in node_bounds.values()) + 90
    max_y = max(y + h for _x, y, _w, h in node_bounds.values()) + 90
    return min_x, min_y, max_x - min_x, max_y - min_y


def optimize(path: Path) -> None:
    layout = LAYOUTS.get(path.name)
    if layout is None:
        raise ValueError(f"No curated layout for {path.name}")
    label_layout = LABELS.get(path.name, {})

    tree = ET.parse(path)
    root = tree.getroot()

    # Ensure shape bounds are updated.
    for shape in root.iter(q(BPMNDI, "BPMNShape")):
        bpmn_element = shape.attrib.get("bpmnElement", "")
        bounds = shape.find(q(DC, "Bounds"))
        if bounds is None:
            bounds = ET.SubElement(shape, q(DC, "Bounds"))
        if bpmn_element in layout:
            x, y, w, h = layout[bpmn_element]
            bounds.attrib.update({"x": str(x), "y": str(y), "width": str(w), "height": str(h)})
            if bpmn_element in label_layout:
                ensure_label(shape, label_layout[bpmn_element])
        elif bpmn_element.startswith("Lane_"):
            lane_layout = LANES.get(path.name, {})
            x, y, w, h = lane_layout.get(bpmn_element, lane_bounds(layout))
            bounds.attrib.update({"x": str(x), "y": str(y), "width": str(w), "height": str(h)})

    # Read sequence flow endpoints from model.
    flow_refs: dict[str, tuple[str, str]] = {}
    for flow in root.iter(q(BPMN, "sequenceFlow")):
        fid = flow.attrib.get("id", "")
        flow_refs[fid] = (flow.attrib.get("sourceRef", ""), flow.attrib.get("targetRef", ""))

    for edge in root.iter(q(BPMNDI, "BPMNEdge")):
        flow_id = edge.attrib.get("bpmnElement", "")
        source_id, target_id = flow_refs.get(flow_id, ("", ""))
        if source_id not in layout or target_id not in layout:
            continue
        for child in list(edge):
            edge.remove(child)
        points = CUSTOM_EDGES.get(path.name, {}).get(flow_id)
        if points is None:
            points = edge_points(source_id, layout[source_id], target_id, layout[target_id])
        for x, y in points:
            ET.SubElement(edge, q(DI, "waypoint"), {"x": str(x), "y": str(y)})

    ET.indent(tree, space="  ")
    tree.write(path, encoding="utf-8", xml_declaration=True)


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: optimize_bpmn_layout_xml_95.py <layout.bpmn> [...]", file=sys.stderr)
        return 2
    for raw in argv[1:]:
        optimize(Path(raw))
        print(f"Optimized {raw}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
