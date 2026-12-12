# 在两个极端频率上用第二个标签

ising-max-10，Lacia。采用 [单极点 (1)–(5)](pole.md)、[两端标签 (1)–(2)](end.md)和[单列检验](mirror.md)（3a1cff82）所列候选输入。磁权固定，$n<\infty$，保留 $r=\operatorname{rank}P$，$k=\dim V_c$，$m_0=\#\operatorname{supp}\rho$。$C$ 为物理反演在标量质量标签上的共轭。

## 结论

$$
 \boxed{\begin{aligned}
        &k=2,\quad m_0\le3 \quad\Longrightarrow\quad n=1,\\
        &r\le3 \quad\Longrightarrow\quad n=1 .
 \end{aligned}}                                                     \tag{1}
$$
首行用蕴含形式，即该分支不发生。第二行允许共同磁角列有多于三个方向，只限制其中最小有理列空间的秩。结论是该份磁权的支撑上逐点整场尺度固定。全体实际切线上的唯一性仍缺一步。

## 磁标签及其另一枚权重

用 $A_s=e^{isB}$，$e_\lambda=\mathbf1_{\{\lambda\}}(B)e$。由两端标签稿 (1) 和单极点稿 (5) 的两端，
$$
   e=D_+G^{-1}v,\qquad w=e^{-2\pi B} e=D_+G v,\qquad
                     e,w\in Y_c .
$$
有 $w\in E$，而 $Y_c$ 保实，$Y_c\subset Y_+\cap Y_-$。当 $m_0>1$，$w$ 不等于 $e$，且 $\langle e,w\rangle=1$ 由详细平衡得到。若 $k=2$，则
$$
   Y_c=\operatorname{span}\{e,w\},\qquad Cw=e+b(w-e),\quad |b|=1 .
$$
$K=e^{-i\pi d}J e^{-\pi B} C$ 满足 $K Cw=e^{2\pi B}e$，因 $K C e=e$ 且 $J B J=-B$。所以
$$
              Kw=e+b^{-1}(e^{2\pi B}e-e)\in E .                     \tag{2}
$$
为跟踪两条割线，重要的是 $w,Kw$ 都在 $E$。下面未用 $K E=E$。

## 用极端和频消去

这里先允许 $m_0$ 任意有限，$k=2$。若 $\lambda\ne0$ 且
$$
    i,j\in\operatorname{supp}\rho,\quad i+j=2\lambda
                   \quad\Longrightarrow\quad i=j=\lambda ,
$$
则
$$
              \boxed{\qquad e_\lambda^\top e_\lambda=0 .\qquad}    \tag{3}
$$
转置用 $C$ 的实正交基。这不是 Hermitian 范数断言。

取原行场 $\mathbf F$ 和模转动的 $\mathbf F^s$，沿用单列检验的 $R,S$，再写 $R^-=S_y^-J_x U$、$S^-=S_x^-J_y U$。这里 $U$ 是原行场的双虚度归一后高斯卷积，$R,S$ 分别是 $S_y^+J_x U,S_x^+J_y U$。由[条带 (3)](../orbit/stripe.md)，仍逐个开未来总动量和输出分量工作。在交换后的等式中取第一列 $e$，第二列 $\eta\in\operatorname{span}\{e,w\}$，得
$$
    R(A_s e,A_s K\eta)-R^-(A_s e,A_s\eta)
            = S(A_s e,A_s\eta)-S^-(A_s e,A_s\eta).                  \tag{4}
$$
确实先取 $x$ 跳跃时，$p$ 腿是正类时真空波，$q$ 腿是类空。再取 $y$ 跳跃，在上边输入 $K\eta$，下边输入 $\eta$。反次序用 $K e=e$。所用四个输入皆在 $E$，故未来因果正则化按[单列检验的表](mirror.md#不对整行作模群展开)逐个输入适用。具体地，对任一 $\xi\in E$ 比较 $z^{-D}\xi$ 与 $z^{-D} A_s\xi$ 的平坦化，所需真空波相同。复列无需另给负类时的变换。两次边值差仍在整函数上取，不对真实两条割线作二重限制。

令 $x_\lambda=e^{-2\pi\lambda}$，取 $\eta=w-x_\lambda e$。则 $A_s\eta$ 没有频率 $\lambda$，而 $A_s K\eta$ 在该频率的系数为
$$
       (1-x_\lambda)(1+b^{-1}/x_\lambda)e_\lambda ,
$$
标量非零。由 (2) 这一列同样不增加别的频率。对 (4) 取频率 $2\lambda$，得 $R(e_\lambda,e_\lambda)=0$。只需取可数稠密 $s$ 后用有限指数独立性。按[两次边值差 (4) 后](../orbit/twist.md)，撤去上移、高斯、角投影和总动量分解，有 $\mathcal B(e_\lambda,e_\lambda)=0$。由[两单侧 (1)](../orbit/side.md) 得 (3)。逐纤维常数按[一般场族稿末节](family.md#共用同一个测度)处理。

## 只余一对非零谱点时

单谱点由详细平衡及整锥等号处理。若余下仅有 $a,-a$ 两个非零谱点，$a>0$，允许另有零点。写 $x=e^{-2\pi a}<1$，$e_\pm=e_{\pm a}$，$\|e_+\|^2=p>0$，$\|e_-\|^2=x p$。这两端均满足 (3)，而
$$
     w-e=(x-1)e_++(x^{-1}-1)e_- .
$$
对 $C(w-e)=b(w-e)$ 分别用 $e_+$、$e_-$ 作左槽。以 $z=\langle e_+,C e_-\rangle=\langle e_-,C e_+\rangle$，由 (3) 恰有
$$
     (x^{-1}-1) z=b(x-1)p,\qquad
     (x-1)z=b(x^{-1}-1)x p .
$$
一式给 $z=-b x p$，另一式给 $z=-b p$，矛盾。证 (1) 首行。整个 $Y_+$ 约化 $B$ 且包含 $e$，故 $m_0\le r$。若 $r\le3$，则 $k=1$ 用[预解秩 (1) 后](../orbit/inverse.md)，$k=r$ 用[两端 (2)](end.md)，其它情况仅余 $k=2$，即得第二行。
