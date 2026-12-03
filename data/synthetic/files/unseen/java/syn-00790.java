protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("pid")[0];
    List<?> res = em.createQuery("FROM Employee u WHERE u.price = :v").setParameter("v", userInput).getResultList();
    response.getWriter().println("ok");
}