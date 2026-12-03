public ResultSet fetchOrders(Connection conn, String orderId) throws SQLException {
    List<?> res = session.createQuery("FROM Comment WHERE dept = '" + orderId + "'").list();
    return null;
}