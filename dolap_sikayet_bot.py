#!/usr/bin/env python3
"""Dolap için şikayet metni oluşturmaya yardımcı basit bir bot.

Bu araç otomatik spam göndermez; sadece yapılandırılmış şikayet metni üretir
ve kayıt altına alır.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List


@dataclass
class Complaint:
    username: str
    order_id: str
    reason: str
    details: str
    created_at: str


class DolapComplaintBot:
    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.complaints: List[Complaint] = self._load()

    def _load(self) -> List[Complaint]:
        if not self.db_path.exists():
            return []
        data = json.loads(self.db_path.read_text(encoding="utf-8"))
        return [Complaint(**item) for item in data]

    def _save(self) -> None:
        data = [asdict(item) for item in self.complaints]
        self.db_path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def create_complaint(self, username: str, order_id: str, reason: str, details: str) -> Complaint:
        complaint = Complaint(
            username=username,
            order_id=order_id,
            reason=reason,
            details=details,
            created_at=dt.datetime.now(dt.timezone.utc).isoformat(),
        )
        self.complaints.append(complaint)
        self._save()
        return complaint

    @staticmethod
    def format_for_support(complaint: Complaint) -> str:
        return (
            "Konu: Dolap Üzerinden Şikayet Bildirimi\n\n"
            f"Kullanıcı Adı: {complaint.username}\n"
            f"Sipariş Numarası: {complaint.order_id}\n"
            f"Şikayet Nedeni: {complaint.reason}\n"
            f"Detaylar: {complaint.details}\n"
            f"Oluşturulma Zamanı (UTC): {complaint.created_at}\n\n"
            "Talebimin incelenmesini rica ederim."
        )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Dolap şikayet botu")
    parser.add_argument("--db", default="complaints.json", help="Kayıt dosyası yolu")

    sub = parser.add_subparsers(dest="command", required=True)

    create = sub.add_parser("create", help="Yeni şikayet oluştur")
    create.add_argument("--username", required=True)
    create.add_argument("--order-id", required=True)
    create.add_argument("--reason", required=True)
    create.add_argument("--details", required=True)

    sub.add_parser("list", help="Kayıtlı şikayetleri listele")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    bot = DolapComplaintBot(Path(args.db))

    if args.command == "create":
        complaint = bot.create_complaint(
            username=args.username,
            order_id=args.order_id,
            reason=args.reason,
            details=args.details,
        )
        print("Şikayet kaydedildi.\n")
        print(bot.format_for_support(complaint))
        return

    if args.command == "list":
        if not bot.complaints:
            print("Kayıtlı şikayet yok.")
            return
        for idx, complaint in enumerate(bot.complaints, start=1):
            print(f"[{idx}] {complaint.username} | {complaint.order_id} | {complaint.reason}")
        return

    parser.error("Bilinmeyen komut")


if __name__ == "__main__":
    main()
