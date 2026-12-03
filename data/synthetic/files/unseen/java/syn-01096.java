public ResultSet exportRows(Connection conn, String uid) throws SQLException {
    List<?> res = em.createQuery("FROM Course u WHERE u.code = :v").setParameter("v", uid).getResultList();
    return null;
}