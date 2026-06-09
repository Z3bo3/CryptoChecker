from pathlib import Path

import customtkinter as ctk
import requests
from datetime import datetime
from tzlocal import get_localzone
import pytz

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

CRYPTOS = {
    "Bitcoin": "bitcoin",
    "Ethereum": "ethereum",
    "Tether": "tether",
    "BNB": "binancecoin",
    "Solana": "solana",
    "XRP": "ripple",
    "USDC": "usd-coin",
    "Dogecoin": "dogecoin",
    "Cardano": "cardano",
    "TRON": "tron",
}

FIATS = ["RUB", "USD", "EUR", "GBP"]


class CryptoConverter(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Crypto Converter")
        self.geometry("550x900")

        header = ctk.CTkFrame(self, height=70)
        header.pack(fill="x", padx=10, pady=(10, 5))

        ctk.CTkLabel(
            header,
            text="Crypto Converter",
            font=("Arial", 28, "bold")
        ).pack(side="left", padx=15)

        self.theme_switch = ctk.CTkSwitch(
            header,
            text="Светлая тема",
            command=self.change_theme
        )
        self.theme_switch.pack(side="right", padx=15)

        self.time_label = ctk.CTkLabel(
            self,
            text="",
            font=("Arial", 22, "bold")
        )
        self.time_label.pack(fill="x", padx=10, pady=5)

        converter = ctk.CTkFrame(self)
        converter.pack(fill="both", expand=True, padx=10, pady=5)

        ctk.CTkLabel(
            converter,
            text="Конвертация криптовалют",
            font=("Arial", 28, "bold")
        ).pack(pady=15)

        self.crypto_var = ctk.StringVar(value="Bitcoin")
        self.fiat_var = ctk.StringVar(value="RUB")

        ctk.CTkOptionMenu(
            converter,
            values=list(CRYPTOS.keys()),
            variable=self.crypto_var,
            command=lambda _: self.reset_result()
        ).pack(pady=10)

        ctk.CTkOptionMenu(
            converter,
            values=FIATS,
            variable=self.fiat_var
        ).pack(pady=10)

        self.amount_entry = ctk.CTkEntry(
            converter,
            height=55,
            font=("Arial", 20),
            placeholder_text="Введите количество криптовалюты"
        )
        self.amount_entry.pack(fill="x", padx=25, pady=20)

        self.result_label = ctk.CTkLabel(
            converter,
            text="Цена будет тут",
            font=("Arial", 34, "bold")
        )
        self.result_label.pack(pady=30)

        ctk.CTkButton(
            converter,
            text="Конвертировать",
            height=55,
            font=("Arial", 20),
            command=self.convert
        ).pack(fill="x", padx=25)

        info_frame = ctk.CTkFrame(self, height=220)
        info_frame.pack(fill="x", padx=10, pady=10)
        info_frame.pack_propagate(False)

        ctk.CTkLabel(
            info_frame,
            text="Топ криптовалют",
            font=("Arial", 22, "bold")
        ).pack(pady=(10, 5))

        self.crypto_list = ctk.CTkScrollableFrame(info_frame, height=150)
        self.crypto_list.pack(fill="both", expand=True, padx=5, pady=5)

        self.update_time()
        self.load_top_crypto()

    def change_theme(self):
        ctk.set_appearance_mode(
            "light" if self.theme_switch.get() else "dark"
        )

    def update_time(self):
        tz = pytz.timezone(str(get_localzone()))
        now = datetime.now(tz).strftime("%d.%m.%Y %H:%M:%S")
        self.time_label.configure(text=f"Дата и Время: {now}")
        self.after(1000, self.update_time)

    def reset_result(self):
        try:
            coin = CRYPTOS[self.crypto_var.get()]

            fiat = self.fiat_var.get().lower()

            data = requests.get(
                f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies={fiat}",
                timeout=10
            ).json()

            price = data[coin][fiat]

            self.result_label.configure(
                text=f"Цена {self.crypto_var.get()}: {price:,.2f} {self.fiat_var.get()}"
            )

        except:
            self.result_label.configure(
                text="Не удалось получить цену"
            )

    def convert(self):
        try:
            amount = float(self.amount_entry.get())

            coin = CRYPTOS[self.crypto_var.get()]
            fiat = self.fiat_var.get().lower()

            data = requests.get(
                f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies={fiat}",
                timeout=10
            ).json()

            result = amount * data[coin][fiat]

            self.result_label.configure(
                text=f"{result:,.2f} {self.fiat_var.get()}"
            )
        except:
            self.result_label.configure(text="Ошибка")

    def load_top_crypto(self):
        try:
            ids = ",".join(CRYPTOS.values())

            data = requests.get(
                f"https://api.coingecko.com/api/v3/simple/price?ids={ids}&vs_currencies=usd,rub",
                timeout=10
            ).json()

            for name, coin_id in CRYPTOS.items():
                card = ctk.CTkFrame(self.crypto_list)
                card.pack(fill="x", pady=4)

                usd = data[coin_id]["usd"]
                rub = data[coin_id]["rub"]

                ctk.CTkLabel(
                    card,
                    text=f"{name}   |   ${usd:,.2f}   |   ₽{rub:,.0f}",
                    font=("Arial", 16)
                ).pack(pady=8)

        except:
            pass


if __name__ == "__main__":
    CryptoConverter().mainloop()


path = "/mnt/data/app.py"
Path(path).write_text(code, encoding="utf-8")
print(path)
