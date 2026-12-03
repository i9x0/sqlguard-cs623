public ResultSet loadStudent(Connection conn, String pid) throws SQLException {
    List<?> res = session.createQuery("FROM Session WHERE phone = '" + pid + "'").list();
    return null;
}