
import os

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters
)


COMPANY = "DigiAscendent"



def main_menu():
    keyboard = [
        [
            InlineKeyboardButton("About Us", callback_data="about"),
            InlineKeyboardButton("Our Services", callback_data="services")
        ],
        [
            InlineKeyboardButton("Get a Quote", callback_data="quote"),
            InlineKeyboardButton("Contact Us", callback_data="contact")
        ]
    ]

    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    context.user_data["awaiting_quote"] = False

    await update.message.reply_text(
        f"Welcome to {COMPANY}! 🚀\n\n"
        "Your digital growth partner.\n\n"
        "We provide modern digital solutions "
        "to help businesses grow online.\n\n"
        "How can we help you today?",
        reply_markup=main_menu()
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()

    context.user_data["awaiting_quote"] = False

    if query.data == "about":

        message = (
            "🏢 ABOUT DIGIASCENDENT\n\n"
            "DigiAscendent is a digital services company "
            "focused on helping businesses establish "
            "and grow their online presence.\n\n"
            "We combine technology, creativity and "
            "digital solutions to help businesses move forward."
        )

    elif query.data == "services":

        message = (
            "💼 OUR SERVICES\n\n"
            "🌐 Website Development\n"
            "Custom websites for businesses and individuals.\n\n"
            "☁️ Website Hosting\n"
            "Reliable hosting solutions for your website.\n\n"
            "🔗 Domain Management\n"
            "Domain registration and management.\n\n"
            "🤖 AI Advertisement Videos\n"
            "AI-powered promotional video creation.\n\n"
            "🎬 Video Editing\n"
            "Professional video editing services.\n\n"
            "📧 Business Email Services\n"
            "Professional email solutions for businesses."
        )

    elif query.data == "quote":

        context.user_data["awaiting_quote"] = True

        message = (
            "📝 REQUEST A QUOTE\n\n"
            "Tell us what service you are interested in "
            "and describe your requirements.\n\n"
            "Example:\n"
            "I need a business website with hosting.\n\n"
            "Please send your requirements below."
        )

    elif query.data == "contact":

        message = (
            "📞 CONTACT DIGIASCENDENT\n\n"
            "Interested in working with us?\n\n"
            "Send us your requirements using the "
            "'Get a Quote' option.\n\n"
            "Email: support@digiascendent.in\n"
            "Website: digiascendent.in"
        )

    else:
        message = "Please select an option from the menu."

    await query.edit_message_text(
        message,
        reply_markup=main_menu()
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if context.user_data.get("awaiting_quote"):

        customer_message = update.message.text

        # Log the enquiry for initial testing
        print(
            f"New enquiry from {update.effective_user.id}: "
            f"{customer_message}"
        )

        context.user_data["awaiting_quote"] = False

        await update.message.reply_text(
            "✅ Thank you for contacting DigiAscendent!\n\n"
            "Your requirements have been received.\n"
            "Our team will get back to you soon.",
            reply_markup=main_menu()
        )

    else:

        await update.message.reply_text(
            "Please select an option from our menu.",
            reply_markup=main_menu()
        )


def main():

    token = os.getenv("BOT_TOKEN")

    if not token:
        raise ValueError("BOT_TOKEN is missing!")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    print("DigiAscendent Telegram Bot is running...")

    app.run_polling()


if __name__ == "__main__":
    main()
