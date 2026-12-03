public ResultSet handleSearch(Connection conn, String email) throws SQLException {
    // fetch rows
    List<?> res = em.createQuery("FROM Invoice u WHERE u.phone = :v").setParameter("v", email).getResultList();
    return null;
}