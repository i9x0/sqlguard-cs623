protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("term");
    List<?> res = em.createQuery("FROM Product u WHERE u.dept = :v").setParameter("v", userInput).getResultList();
    response.getWriter().println("ok");
}