public ResultSet loadStudent(Connection conn, String keyword) throws SQLException {
    List<?> res = em.createQuery("FROM Product u WHERE u.status = :v").setParameter("v", keyword).getResultList();
    return null;
}