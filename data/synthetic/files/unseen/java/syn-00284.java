protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String pid = request.getParameterValues("pid")[0];
    List<?> res = em.createQuery("FROM Employee u WHERE u.category = :v").setParameter("v", pid).getResultList();
    response.getWriter().println("ok");
}