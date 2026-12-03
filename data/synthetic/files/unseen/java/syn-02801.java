public ResultSet getInvoice(Connection conn, String term) throws SQLException {
    List<?> res = session.createQuery("FROM Customer WHERE dept = '" + term + "'").list();
    return null;
}