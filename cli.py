import sys
import click
from dotenv import load_dotenv

# Load .env before initializing the BinanceClient
load_dotenv()

from bot.validators import validate_all
from bot.orders import place_market_order, place_limit_order, place_stop_market_order
from bot.logging_config import setup_logger

logger = setup_logger("cli")

@click.command()
@click.option("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
@click.option("--side", required=True, help="BUY or SELL")
@click.option("--type", "order_type", required=True, help="MARKET, LIMIT, or STOP_MARKET")
@click.option("--quantity", required=True, help="Order quantity (e.g. 0.01)")
@click.option("--price", default=None, help="Required for LIMIT orders (default: None)")
@click.option("--stop-price", default=None, help="Required for STOP_MARKET orders (default: None)")
@click.version_option(version="trading-bot v1.0.0", prog_name="TradeForge")
def trade(symbol, side, order_type, quantity, price, stop_price):
    """Executes a trade on the Binance Futures Testnet."""
    click.echo(click.style("═══ Binance Futures Testnet ═══\n", fg="cyan", bold=True))
    
    try:
        data = validate_all(symbol, side, order_type, quantity, price, stop_price)
    except ValueError as e:
        click.echo(click.style(f"Validation Error: {str(e)}", fg="red"))
        sys.exit(1)
        
    click.echo(click.style("Order Summary", bold=True, underline=True))
    for k, v in data.items():
        if v is not None:
            click.echo(f"  {k.ljust(12)}: {v}")
    click.echo("")
    
    try:
        if data["order_type"] == "MARKET":
            result = place_market_order(data["symbol"], data["side"], data["quantity"])
        elif data["order_type"] == "LIMIT":
            result = place_limit_order(data["symbol"], data["side"], data["quantity"], data["price"])
        elif data["order_type"] == "STOP_MARKET":
            result = place_stop_market_order(data["symbol"], data["side"], data["quantity"], data["stop_price"])
            
        click.echo(click.style("✅ Order placed successfully!\n", fg="green", bold=True))
        click.echo(f"  Order ID   : {result.get('orderId')}")
        click.echo(f"  Status     : {result.get('status')}")
        click.echo(f"  Executed   : {result.get('executedQty')}")
        if data["order_type"] != "STOP_MARKET":
            click.echo(f"  Avg Price  : {result.get('avgPrice')}")
            
    except Exception as e:
        logger.error(f"Order failed from CLI: {str(e)}")
        click.echo(click.style(f"❌ Order failed: {str(e)}", fg="red", bold=True))
        sys.exit(1)

if __name__ == "__main__":
    trade()
