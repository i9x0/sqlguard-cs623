public ResultSet lookup(Connection conn, String status) throws SQLException {
    List<?> res = session.createQuery("FROM Device WHERE created_at = '" + status + "'").list();
    return null;
}