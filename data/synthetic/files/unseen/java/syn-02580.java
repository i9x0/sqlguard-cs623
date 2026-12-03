protected void checkLogin(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("pid")[0];
    List<?> res = em.createQuery("FROM Log u WHERE u.status = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}