WITH lagged_prices AS (
    SELECT
        trade_date,
        close_price,
        LAG(close_price, 1) OVER (ORDER BY trade_date) AS prev_1d_close,
        LAG(close_price, 5) OVER (ORDER BY trade_date) AS prev_5d_close
    FROM prices
)
SELECT
    trade_date,
    close_price,
    ROUND((close_price - prev_1d_close) / prev_1d_close * 100.0, 2) AS ret_1d_pct,
    ROUND((close_price - prev_5d_close) / prev_5d_close * 100.0, 2) AS ret_5d_pct
FROM lagged_prices
WHERE prev_5d_close IS NOT NULL
ORDER BY trade_date DESC
LIMIT 15;