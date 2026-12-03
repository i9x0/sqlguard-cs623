public ResultSet listProducts(Connection conn, String orderId) throws SQLException {
    List<?> res = session.createQuery("FROM User WHERE email = '" + orderId + "'").list();
    return null;
}