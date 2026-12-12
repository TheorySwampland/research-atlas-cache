# 临界读数密度的对数上盖

本端 ising-03，Lacia。采用[平方根法向尾 (1)、(7)](power.md)、[短集合的型演算](small.md)与[自身采样](rough.md)的候选前提。工作在[统一单位](germ.md#统一单位)中，记完整位置概率 $\rho$，相应的法向动量 $K$，$\Gamma(F,G)=[F,[K^2,G]]/2$。$z$ 取[推进 Gaussian 稠密族](power.md)，$\mathbb E_z$ 为其谱积分。这里对固定向量取定量常数，逐点结论再传至指定切线。使用 $\ell(q)=\log(e/q)$，$0<q\le1$。

## 一维测度引理

设 $\lambda$ 为实线上总质量至多 $C$ 的正测度，且对实 $f\in C_c^\infty(\mathbb R)$，$R\ge1$，
$$
  \left|\int f'\,d\lambda\right|\le C
       \left(\sqrt R\|f\|_{L^2(\lambda)}
               +R^{-1/2}\|f'\|_{L^2(\lambda)}+\|f\|_\infty\right).
                                                                    \tag{1}
$$
则对任意 Borel 集 $D$，$|D|\le q$，
$$
       \boxed{\qquad
                 \lambda(D)\le C' q\,\ell(q)^2 .
          \qquad}                                                   \tag{2}
$$
特别有密度且该密度的 $L^p$ 范数为 $O(p^2)$，$1\le p<\infty$。例如按递减重排，前 $q$ 长度所携质量至多 (2)，故重排值在 $q\le1$ 时至多 $C'\ell(q)^2$，余段用总质量即可。

先取有界开集 $D$。固定平移后的嵌套二幂格，使所有格端点均非 $\lambda$ 原子。令 $h_j=2^{-j}$，$a_j$ 为 $\mathbf1_D$ 在长度 $h_j$ 的格片上的 Lebesgue 平均，$X_j=\int a_j d\lambda$，$j\ge0$。有
$$
  0\le a_j\le M_j=\min(1,q/h_j),\qquad |a_{j+1}-a_j|\le a_j .
$$
取 $f_j$ 为 $a_{j+1}-a_j$ 从负无穷起的原函数，故在各格片端点为零，且 $|f_j|\le h_j a_j$。这是紧支分片线性测试，在 (1) 中可用，因平滑后导数在 $\lambda$ 几乎处处收敛且一致有界。取 $R=h_j^{-1}$ 得
$$
   X_{j+1}\le X_j+
             C'\sqrt{h_j M_j X_j}+C'h_j M_j .
$$
故 $\sqrt{X_{j+1}}\le\sqrt{X_j}+C''\sqrt{\min(q,h_j)}$。由 $X_0\le Cq$ 及几何和得 $\sup_j X_j\le C''' q\ell(q)^2$。每个 $D$ 内部点最终有 $a_j=1$，故 Fatou 给 (2)。通过有界截断和开集外逼近得任意 Borel 集的版本。$q$ 离开零时可直接用总质量。

## 标量读数

对[法向剖面](normal.md#结论)另加 $\|g_p''\|_\infty\le C p^2$，同样允许固定常数归一。令
$$
          A=\rho(g_p),\qquad G=p^{-2}\rho((g_p')^2),\qquad U=pA .
$$
$g_p$ 为实。对任意 $p\ge2$、$|D|\le q$，
$$
          \boxed{\quad
       \mathbb E_z[G^2\mathbf1_{\{U\in D\}}]
                             \le C_z q\,\ell(q)^2 .
            \quad}                                                  \tag{3}
$$
确实令 $\lambda$ 为 $G^2$ 加权的 $U$ 分布，在 (1) 用的测试 $f$ 给出乘子 $V=Gf(U)$。由变分导数和剖面上盖，
$$
 \begin{aligned}
    &\Gamma(A,V)=p^3G^2 f'(U)+f(U)\Gamma(A,G),\qquad
                            |\Gamma(A,G)|\le Cp^2,\\
    &\Gamma(V,V)\le C p^4 G^2 |f'(U)|^2+C p^2\|f\|_\infty^2,\qquad
                    \|Vz\|=\|f\|_{L^2(\lambda)} .
 \end{aligned}
$$
这里 $\Gamma(G,G)\le Cp^2$ 只需要新加的一阶剖面导数的导数界。由型极化，
$$
   \mathbb E_z\Gamma(A,V)=
         \Re\langle KAz,KVz\rangle-\Re\langle K^2z,AVz\rangle,\qquad
   \|KVz\|\le C_z(p^2\|f'\|_{L^2(\lambda)}+p\|f\|_\infty).
$$
在中间能量内积按 $K=R p^2$ 分带。低带把两份 $K$ 都移至 $A$ 端，用[法向平方根稿 (7)](power.md#转入法向动量)。高带对 $KAz$ 用该稿 (1)。除以 $p^3$ 后就是 (1)，从而得 (3)。

对 $m_p=\rho(\chi e^{ip\phi})$、$Q=\rho(\chi^2|\phi'|^2)$，其中 $\chi$ 实光滑紧支、$\phi$ 在其邻域光滑实值，有
$$
     \sup_{c\in\mathbb C,\ p\ge2}
         \mathbb E_z[Q^2\mathbf1_{\{p|m_p-c|\le q\}}]
                                 \le C_z q\,\ell(q)^2 .             \tag{4}
$$
因为实虚部两份 $G$ 之和至少为 $Q$，平方和至少为 $Q^2/2$。圆盘的两份投影长度至多 $2q$。这里权重较[原短集合稿 (2)](small.md#复振幅)多一次平方，仍保留全部 $Q>0$ 的零集检验。若只用原稿的 $G$ 及原范数条件，也可把原稿低带一项 $Rq$ 换成 $C\sqrt R q$，高带为 $C R^{-1/2}(\sqrt X+q)$。取 $R=q^{-2/3}$，吸收 $\sqrt X$ 项后得 $X\lesssim q^{2/3}$。

## 自身采样

用[局部振荡核 (2)](rough.md#一枚有号卷积核)，设 $k$ 为 $k_\theta$ 在 $1\le\theta\le11/10$ 的归一平均。则 $|\psi'|\le C k$，因正弦在两段上有共同绝对下界。取 $0<t\le1/2$，记
$$
   Z_t(y)=t^{-3/2}\int\psi((y-x)/t)d\rho(x),\qquad
   G_t(y)=t^{-1}\int k((y-x)/t)d\rho(x),\qquad
                         T(s)=s/(1+s)\quad(s\ge0).
$$
固定实紧窗 $0\le\chi\le1$。令
$$
             \lambda_t(D)=\mathbb E_z\int
                   \chi(y)G_t(y)T(G_t(y))
                                       \mathbf1_{\{Z_t(y)\in D\}}dy .
$$
有一致上盖
$$
        \boxed{\qquad
       \sup_{0<t\le1/2,\ |D|\le q}\lambda_t(D)
                                \le C_z q\,\ell(q)^2 .
          \qquad}                                                   \tag{5}
$$
总质量不超过 $\|z\|^2$。以下验证 (1)，关键是 $T^2\le sT$。

取 $\theta=pt$ 如上，$a$ 为在 $\chi$ 支撑的五邻域为一的实光滑紧窗，置
$$
  A_p=\rho(a(x)e^{ipx}),\qquad
  B_p=\frac{\sqrt t}{b_0(pt)}
         \int e^{ipy}\chi(y)T(G_t(y)) f(Z_t(y))\,dy .
$$
按[原交叉项 (3)](rough.md#非负的交叉项)，在 $tV'_{B_p}$ 的主项中出现
$$
        -\frac1{b_0(pt)t}\int e^{ipy}\chi(y) T(G_t(y)) f'(Z_t(y))
                                               \psi'((y-x)/t)\,dy .
$$
另有一项将 $t^{-1}$ 换为 $t^{-1/2}$，$Tf'$ 换为 $T'f$，$\psi'$ 换为 $k'$，绝对值至多 $C\sqrt t\|f\|_\infty$。由实虚两份同名交叉项，按 $\theta$ 归一平均，得
$$
          \operatorname{av}_\theta p^{-2}
           \sum_{j=1}^2\mathbb E_z\Gamma(A_{p,j},B_{p,j})
                 =\int f'\,d\lambda_t+O_z(\sqrt t\|f\|_\infty).
$$
被积式中位置积分从 $x$ 换成 $y=x+tu$，$k_\theta$ 的平均正好给 $G_t$。主项的平方由 Cauchy 及 $|\psi'|\le Ck$ 控制在
$$
            C\int t^{-1} k((y-x)/t)\chi(y)T(G_t(y)) |f'(Z_t(y))|^2dy .
$$
因此 $\sum_j\|K B_{p,j} z\|^2\le C_z t^{-2}
(\|f'\|_{L^2(\lambda_t)}^2+t\|f\|_\infty^2)$。用 $T^2\le s T$ 及 Plancherel 另得
$$
            \operatorname{av}_\theta\sum_j\|B_{p,j}z\|^2
                                 \le C t^2\|f\|_{L^2(\lambda_t)}^2 .
$$
同标量读数的能量分带，低带用 $p^{-2} C_z p^3\sqrt R$ 乘后一式的平方根，高带用 $p^{-2} C_z p R^{-1/2}$ 乘前一平方根，$p t$ 留在正紧段。端项由 $C_z\|f\|_\infty$ 控制。得到对 $\lambda_t$ 一致的 (1)，从而有 (5)。

## 逐切线的后果

对每一枚指定切线，内部共同谱上的几乎每枚位置概率 $\nu$，又对 $\nu$ 几乎每个 $x$，有
$$
       \boxed{\qquad
          d_{2^{-j}}(\nu,x)\ge j^{-1-\epsilon}
                \quad\text{最终成立，}\qquad \epsilon>0 .
             \qquad}                                                \tag{6}
$$
为看清 (5) 的权重，选 $k$ 正的一段开区间与其中一段紧子区间 $I$，后者有正长度。存在 $c,c'>0$，在 $u\in I$ 上
$$
             G_t(x+tu)\ge c\,t^{-1}\rho((x-c't,x+c't)).
$$
对每枚概率的几乎每个自身采样点，右侧下极限严格为正。确实绝对连续部分几乎处处密度为正，奇异部分相对密度趋无穷。故用 (5) 中的权重，在 $\chi$ 为一的开区间内部，几乎处处有
$$
       \liminf_{t\downarrow0}\int k(u)\chi(x+tu)T(G_t(x+tu))\,du>0 .
$$
当 $d_{12t}(\rho,x)\le q$ 时，$|Z_t(x+tu)|\le C_\psi q$ 对所有 $k$ 支撑内的 $u$ 成立。把 (5) 写回 $d\rho(x)\,k(u)du$ 积分，取 $12t=2^{-j}$、$q=j^{-1-\epsilon}$，其上盖可求和。由 Tonelli 及上述正下极限得完整位置的 (6)。可数紧窗穷尽及可数 $\epsilon$ 后，此零集结论经稠密性传给所有带内向量。按[统一单位稿末节](germ.md#去掉稠密性及外部横移)消去 $Y$，给每枚指定切线的结论。

同样对预定的实光滑紧窗 $f$，在 $\nu(f^2)>0$ 时，[短集合稿 (7)](small.md#内部紧窗)的内部频块满足
$$
           \int_{2^j}^{2^{j+1}}p\,|\nu(f(x)e^{ipx})|^2 dp
                       \ge j^{-2-\epsilon}\qquad(j\text{ 充分大}).
$$
确实先在完整位置对固定内频段用 (4) 及原稿的对数平均，选 $q=j^{-1-\epsilon/4}$ 足以求和。权重用 $\rho(f^2)^2$ 不影响正质量集上的结论。再按原稿对可数有理窗作横移后的频率卷积，固定乘法常数由指数余量吸收。

**限制**　(3)–(5) 的常数未对任意 Hilbert 单位向量一致化。没有证明全部条件概率都有密度，亦未从 (6) 排除粗糙的连续部分。
