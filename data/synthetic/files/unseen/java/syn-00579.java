public ResultSet lookup(Connection conn, String code) throws SQLException {
    List<?> res = em.createQuery("FROM Course u WHERE u.name = :v").setParameter("v", code).getResultList();
    return null;
}