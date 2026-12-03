public ResultSet findCustomer(Connection conn, String city) throws SQLException {
    List<?> res = session.createQuery("FROM Customer WHERE owner_id = '" + city + "'").list();
    return null;
}