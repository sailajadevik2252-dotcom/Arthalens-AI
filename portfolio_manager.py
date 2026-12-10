

def add_position(
    portfolio,
    symbol,
    quantity,
    purchase_price,
    sector="Unknown"
):
    """Add a virtual stock position to the portfolio."""

    symbol = symbol.strip().upper()
    sector = sector.strip()

    if not symbol:
        raise ValueError("Stock symbol cannot be empty.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    if purchase_price <= 0:
        raise ValueError("Purchase price must be greater than zero.")

    portfolio.append({
        "symbol": symbol,
        "quantity": quantity,
        "purchase_price": purchase_price,
        "sector": sector if sector else "Unknown"
    })

    return portfolio

    """Add a virtual stock position to the portfolio."""

    symbol = symbol.strip().upper()

    if not symbol:
        raise ValueError("Stock symbol cannot be empty.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    if purchase_price <= 0:
        raise ValueError("Purchase price must be greater than zero.")

    portfolio.append({
        "symbol": symbol,
        "quantity": quantity,
        "purchase_price": purchase_price
    })

    return portfolio


def calculate_portfolio(portfolio, current_prices):
    """Calculate investment value and profit/loss."""

    results = []
    total_invested = 0
    total_current_value = 0

    for position in portfolio:
        symbol = position["symbol"]

        quantity = position["quantity"]
        purchase_price = position["purchase_price"]

        current_price = current_prices.get(symbol)

        if current_price is None or current_price <= 0:
            continue

        invested = quantity * purchase_price
        current_value = quantity * current_price
        profit_loss = current_value - invested

        results.append({
            "symbol": symbol,
            "quantity": quantity,
            "invested": invested,
            "current_value": current_value,
            "profit_loss": profit_loss
        })

        total_invested += invested
        total_current_value += current_value

    total_profit_loss = total_current_value - total_invested

    return {
        "positions": results,
        "total_invested": total_invested,
        "total_current_value": total_current_value,
        "total_profit_loss": total_profit_loss
    }


def check_position_limits(results, max_position_percent=10):
    """Check whether any stock exceeds the position-size limit."""

    warnings = []

    total_value = results["total_current_value"]

    if total_value <= 0:
        return warnings

    for position in results["positions"]:
        position_percent = (
            position["current_value"] / total_value
        ) * 100

        if position_percent > max_position_percent:
            warnings.append(
                f"{position['symbol']} exceeds the "
                f"{max_position_percent}% position limit "
                f"({position_percent:.2f}%)."
            )

    return warnings

def check_sector_limits(
    results,
    portfolio,
    max_sector_percent=30
):
    """Check whether any sector exceeds its exposure limit."""

    warnings = []
    total_value = results["total_current_value"]

    if total_value <= 0:
        return warnings

    sector_values = {}

    for position in results["positions"]:
        symbol = position["symbol"]

        portfolio_position = next(
            (
                item for item in portfolio
                if item["symbol"] == symbol
            ),
            None
        )

        if portfolio_position is None:
            continue

        sector = portfolio_position.get("sector", "Unknown")

        sector_values[sector] = (
            sector_values.get(sector, 0)
            + position["current_value"]
        )

    for sector, value in sector_values.items():

        exposure = (value / total_value) * 100

        if exposure > max_sector_percent:
            warnings.append(
                f"{sector} sector exceeds the "
                f"{max_sector_percent}% exposure limit "
                f"({exposure:.2f}%)."
            )

    return warnings

def calculate_drawdown(current_value, peak_value):
    """Calculate portfolio drawdown from its highest recorded value."""

    if peak_value <= 0:
        return 0.0

    drawdown = (
        (peak_value - current_value) / peak_value
    ) * 100

    return max(0.0, drawdown)
def update_position_price(portfolio, current_prices, symbol, new_price):
    """Update the current price of an existing virtual stock."""

    symbol = symbol.strip().upper()

    if new_price <= 0:
        raise ValueError("Price must be greater than zero.")

    if not any(item["symbol"] == symbol for item in portfolio):
        raise ValueError("Stock not found in portfolio.")

    current_prices[symbol] = new_price

    return current_prices