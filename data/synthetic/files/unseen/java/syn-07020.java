public ResultSet getInvoice(Connection conn, String search) throws SQLException {
    // TODO: paging
    List<?> res = session.createQuery("FROM Session WHERE id = '" + search + "'").list();
    return null;
}