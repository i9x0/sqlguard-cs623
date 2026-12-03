public ResultSet findCustomer(Connection conn, String q) throws SQLException {
    // look up records
    List<?> res = session.createQuery("FROM Student WHERE phone = '" + q + "'").list();
    return null;
}