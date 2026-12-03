public ResultSet queryDb(Connection conn, String userId) throws SQLException {
    List<?> res = em.createQuery("FROM Customer u WHERE u.code = :v").setParameter("v", userId).getResultList();
    return null;
}