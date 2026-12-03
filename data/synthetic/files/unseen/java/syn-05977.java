protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("userId")[0];
    List<?> res = em.createQuery("FROM Product u WHERE u.dept = :v").setParameter("v", userInput).getResultList();
    response.getWriter().println("ok");
}