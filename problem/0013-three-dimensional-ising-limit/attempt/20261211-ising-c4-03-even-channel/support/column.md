# 真面条件矩阵的每一非零方向都发散

ising-03，Lacia。版本 1，2026-12-12 UTC。取[单面纤维](fiber.md)中的同一圆盘、环带、$\mathscr H_e,\rho_e,D_e$，采用[任意局域左因子 (1)](ideal.md)的全部候选输入。下文的实相容外响应 $H$ 中心化、平移不变并满足三次上盖，可以不取标量。没有时间反射不变性时 $D_e$ 不必自伴。

## 结论

若 $H\ne0$，则对几乎所有环带记录 $e$，

$$
 \boxed{\quad\ker D_e=0,\qquad
         \operatorname{Ran}D_e\ \cap\
                 \operatorname{Ran}\rho_e^{1/2}=\{0\}.\quad}         \tag{1}
$$

等价地，有一个满测集使每个 $e$ 在其中、每个 $0\ne u\in\mathscr H_e$ 都满足

$$
               \sum_i\frac{|\langle v_i,D_e u\rangle|^2}{\lambda_i}
                            =\infty,                                \tag{2}
$$

其中 $v_i,\lambda_i$ 为 $\rho_e$ 的正交归一本征基与本征值。同一结论对 $D_e^*$ 成立。因而这两个迹类算子都是单射且值域稠密。将 $D_e$ 换为 $D_e+c(e)\rho_e$，其中 $c(e)$ 是任意有限复数，(1)–(2) 仍在原来的满测集上同时成立。这些结论只涉及同一实际切线。

## 证明

给定可测单位向量族 $u_e$，允许只在一枚正概率环带事件 $F$ 上定义，在其外填零。设 $D_e u_e=\rho_e^{1/2}w_e$ 且 $\|w_e\|\le K$ 在 $F$ 上。取 $\mathscr B$ 中非零投影 $P_e=|u_e\rangle\langle u_e|$，则

$$
 \begin{aligned}
      \phi(PB)
        &=\int_F\langle u_e,B_e D_e u_e\rangle\,d\pi(e),\\
      |\phi(PB)|&\le K
           \left(\int_F\|B_e\rho_e^{1/2}\|_{\rm HS}^2
                                               d\pi(e)\right)^{1/2}
                       \le K\|B\Omega\| .
 \end{aligned}
$$

此式在全部 $\mathscr B$ 上成立，故尤其对 $\mathcal A_r$ 成立。$P$ 属于 $\mathcal A_{3r}$，于是[左因子判据](ideal.md)给出 $H=0$，矛盾。

为得到不依赖 $u$ 的满测集，考虑有界算子族

$$
         L_e:\mathscr H_e\oplus\mathscr H_e\longrightarrow\mathscr H_e,
                 \qquad L_e(u,w)=D_eu-\rho_e^{1/2}w .
$$

其核投影为 $\lim_{n\to\infty}(I+nL_e^*L_e)^{-1}$ 的强极限，可测。若在正概率集上核非零，从可数基本截面中选择第一个投影非零者即可给出可测非零解。因 $\rho_e$ 忠实，解的第一分量非零。两分量同除 $\|u\|$，再按 $\|w\|$ 分档到正概率子集，就与上段矛盾。故 $\ker L_e=0$ 几乎处处，这同时排除 $\ker D_e$ 和非零值域交。谱分解直接给出 (2)。

把 $H$ 换为时间反射后的外响应，仍满足全部前提且非零。由[纤维稿 (3)](fiber.md)，其条件矩阵正是 $D_e^*$，故两条件同时成立。最后 $c(e)\rho_e$ 的值域包含于 $\operatorname{Ran}\rho_e^{1/2}$，所以不改变结论。

## 有限维方向与谱截断

在 (1) 对应的满测集上，任取有限维空间 $E\subset\mathscr H_e$。令 $\Pi_M=\mathbf1_{[e^{-M},1]}(\rho_e)$。则

$$
 \lim_{M\to\infty}\inf_{\substack{u\in E\\\|u\|=1}}
                 \|\rho_e^{-1/2}\Pi_M D_e u\|=\infty .              \tag{3}
$$

确实，各固定截断是有界算子，球面紧，截断范数随 $M$ 递增。若下确界不趋于无穷，可取聚点使全部截断一致有界，与 (2) 矛盾。这个结论没有给出统一增长率。

特别地，为排除一枚 $H$，只须在某一枚正概率环带事件上找到**一个**非零方向使 (2) 有限，方向可以随环带改变。上游未提供这样的方向。即使选择 $\rho_e$ 的最大本征向量，(2) 仍未取得可求和上盖。对[自旋二对照](spin.md)同样成立。
