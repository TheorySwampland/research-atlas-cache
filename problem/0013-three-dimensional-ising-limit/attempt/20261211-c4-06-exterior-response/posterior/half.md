# 真面法向读数的有限能量和谱尾

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 采用[带切向修正的通量 (1)–(8)](compensation.md)、[真面能量域 (1)–(9)](domain.md)、[投影 (1)–(8)](projection.md)及其候选输入。对每条实际切线工作。$A$ 是正时间生成元，$\Lambda_k$ 是它在水平动量 $k$ 的表示，$r=|k|>0$，$a_X(t)=\mathfrak a_X(t)$ 是迹振幅包络。

## 结论

[能量域稿](domain.md)的 $B_X,N_X=A B_X$ 满足
$$
 \boxed{\quad
       \|\Lambda_k^{3/2}B_X(k)\|_k
             =\|\Lambda_k^{1/2}N_X(k)\|_k
                    \le C r^{3/2}a_X(1/r) .
       \quad}                                                        \tag{1}
$$
特别地对光滑紧支面窗 $f$，
$$
 \begin{split}
   &\int\|\nabla_y N_X(f)\|^2d^2y
         =\|A^{1/2}N_X(f)\|_2^2
         \le C\int r^3 a_X(1/r)^2|\widehat f(k)|^2
                                        \frac{d^2k}{(2\pi)^2},\\
   &\hspace{12mm}
    \|S_{h,X}(f)+2A q_{h,X}(f)-N_X(f)\|_2
                           \le C\sqrt h\,\|f\|_{\dot H^{3/2}} .
 \end{split}                                                        \tag{2}
$$
$q_h$ 是应力迹的逆质量平方波，$S_h$ 是双位移的完整二次权环带和。第二行对每一固定的 $f$ 还有 $o(\sqrt h)$，因为 $S_h+2Aq_h=e^{-hA}N_X$ 且 $(1-e^{-h\lambda})/\sqrt h\to0$，被 $\sqrt{\lambda}$ 上盖。第一行给出真面型域中的实际梯度。它同时能控制随真面记录变化的平方场总量。

## 在时间积分中取半次幂

以 $1/r$ 作长度单位，只须取 $r=1$。记 $U_{t,k}$ 为迹点预测，$Y(k,t)$ 同[能量域稿 (4)](domain.md)，即先在高度 $t$ 的迹点预测上作用面权 $e^{-ik\cdot z}$ 的法向通量，再取动量 $k$。该稿 (6) 的等式为
$$
        N_X(k)=2\int_0^\infty
                  [\sinh(t)\Lambda_k U_{t,k}-tY(k,t)]\,dt .
                                                                    \tag{3}
$$
现在用[切向修正 (8)](compensation.md)，代入的单位频率是 $t k$。由于 $L_g$ 多一次逆长度，而水平动量范数少一次逆长度，
$$
 \begin{aligned}
    \|\Lambda_k^{1/2}[Y(k,t)-(\Lambda_k+t)U_{t,k}]\|_k
           &\le C a_X(t)t^{-3/2}(1+|\log t|)^2 &&(t\le1),\\
    \|\Lambda_k^{1/2}Y(k,t)\|_k
           &\le C a_X(t)t^{-5/2}                 &&(t\ge1).
 \end{aligned}                                                       \tag{4}
$$
首行确切地为 $t^{-7/2}$ 乘 $t^2$ 及对数项。用[能量域稿 (5) 前](domain.md)的谱上盖，$t\le1$ 时 (3) 被积差作用半次幂后的范数至多
$$
 \begin{split}
     &(\sinh t-t)\|\Lambda_k^{3/2} U_{t,k}\|_k
             + t^2\|\Lambda_k^{1/2}U_{t,k}\|_k\\
     &\qquad +t\|\Lambda_k^{1/2}[Y(k,t)-(\Lambda_k+t)U_{t,k}]\|_k
              \le C a_X(t)t^{-1/2}(1+|\log t|)^2.
 \end{split}
$$
大端用 (4) 及质量上盖
$$
           e^t\|\Lambda_k^{3/2}U_{t,k}\|_k
                    \le C a_X(1)t^{-5/4+\delta/2}.
$$
确实质量权为 $m^4(1+m^2)e^{-2t\sqrt{1+m^2}}d\rho_{0,X}/2$。在小质量用 $\sqrt{1+m^2}-1\ge c m^2$ 及 $\rho_{0,X}([0,l])\le C a_X(1)^2 l^{1-2\delta}$，大质量指数吸收所有固定次幂。选包络指数 $0<\delta<1/2$，$a_X(t)\le a_X(1)\max(t^\delta,t^{-\delta})$，两端都有绝对可积上盖。闭图给 (1)，按谱反演得 (2)。

## 非定常测度

沿用[能量域稿 (9)](domain.md)的 $\mathfrak m,c_B,c_\parallel,c_N$，其中 $\mathfrak m$ 可有无穷总质量。若 C 失败并用该稿的所有输入，则存在有限常数 $c_E>0$，使
$$
 \boxed{\quad
   \int \|A^{1/2}N_X(f)\|_2^2\,d\mathfrak m(X)
                     =c_E\|f\|_{\dot H^{3/2}}^2,\qquad
       4c_\parallel c_E>c_N^2,\quad c_E>c_N .
       \quad}                                                       \tag{5}
$$
首式由 (1)、$\sup_t\int a_X(t)^2d\mathfrak m<\infty$ 及旋转伸缩协变。令 $L=\Lambda_k/r$，对 $1<r<2$ 的面积概率与 $d\mathfrak m$ 在 $B_X(k)$ 上读谱。$L$ 支在 $[1,\infty)$，零至三阶矩分别为 $c_B,4c_\parallel,c_N,c_E$。前稿已得 $c_B c_N>16c_\parallel^2$，故谱不集中在一点。Cauchy 及谱下限给两式严格不等号。

在两份分离实面窗上，(5) 的双线性极化有正核，
$$
         \int (A^{1/2}N_X(f),A^{1/2}N_X(g))\,d\mathfrak m(X)
             =\frac{9c_E}{2\pi}\iint
                        \frac{f(x)g(y)}{|x-y|^5}\,d^2x\,d^2y .
                                                                    \tag{6}
$$
由二维 Poisson 核 $h(2\pi)^{-1}(h^2+|x|^2)^{-3/2}$ 对 $h$ 取负三阶导，在分离处送 $h\downarrow0$ 即得。相反，同两窗在不加 $A^{1/2}$ 的 (9) 配对平均为零。特别是若 C 失败，不可能每一枚实际切线的 $N_X(f)$ 都只读 $\operatorname{supp} f$ 的任意小邻域。事实上，对 $f,g$ 支撑分离，若两读数各只读自己的小邻域，则将后一张记录升高 $h$，与前者的配对是 $h$ 的偶函数且在零点可微，由[分离平移 (1)][translation]及[相对表][mix]。对二次读数先用有界读数逼近，分离时平移二阶导数由两份一次范数的乘积一致上盖，故一阶传到极限。于是右导数为零，而能量型域给该右导数为 $-(A^{1/2}N_X(f),A^{1/2}N_X(g))$，与非负非零两窗的 (6) 冲突。这里的局部可测性强于[能量域 (7)](domain.md)的凸分隔测试。

**范围与版本**　此页把 $N$ 放入型域，不说明它已在 $A$ 的算子域，更没有把混合核 (6) 的符号改为相反方向。采用带切向修正通量 19e907538f79、标记梯度 1d5147843e25、真面能量域 f35ff6e4ed39、投影 3890173803ff。

[translation]: ../../20261211-conformal-locality/local/translation.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
