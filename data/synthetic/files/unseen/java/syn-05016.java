public ResultSet checkLogin(Connection conn, String pid) throws SQLException {
    List<?> res = em.createQuery("FROM Ticket u WHERE u.name = :v").setParameter("v", pid).getResultList();
    return null;
}