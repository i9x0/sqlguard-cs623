public ResultSet getInvoice(Connection conn, String keyword) throws SQLException {
    // fetch rows
    List<?> res = session.createQuery("FROM Log WHERE phone = '" + keyword + "'").list();
    return null;
}