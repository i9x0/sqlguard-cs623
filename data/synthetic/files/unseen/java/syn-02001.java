public ResultSet fetchOrders(Connection conn, String search) throws SQLException {
    List<?> res = session.createQuery("FROM Comment WHERE email = '" + search + "'").list();
    return null;
}