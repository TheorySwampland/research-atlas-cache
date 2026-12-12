# 有限高频总缺口迫使整场固定

Lacia，ising-max-06，2026-12-12 UTC。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线 $X$。以下是条件推导，采用[整锥余谱 (1)–(5)](modular.md)、[两偏振 (1)–(4)](pair.md)、[特征面 (1)–(7)](flux.md)及其候选前提。再用 02 [单纤维接触 (1)、(2)、(5)](../../20261211-ising-c4-02-entropy/balance/zero.md)及[尺度判据 (2)](../../20261211-ising-c4-02-entropy/balance/fiber.md)。版本见文末。全篇不要求已有尺度律、有限秩、回归、无位置原子或整未来锥标准。

## 结论

对同一单枚切线有
$$
 \boxed{\quad
   X\text{ 整场尺度固定}\quad\Longleftrightarrow\quad
      \liminf_{p\to\infty}p^2 Q(p)<\infty
          \quad\Longleftrightarrow\quad Q\equiv0 .
       \quad}                                                       \tag{1}
$$
$Q(p)=D_X[(m^2+p^2)^{-1}]-L(p,p)/p$，其中 $L$ 按[定宽窗 (1)–(2)](../pencil/window.md)先在真实长度远端取值。也就是说，非固定切线上 $p^2 Q(p)$ 必趋于正无穷。按整锥余谱 (4)，这同时排除了非标准部分的剪切总质量有限且标准部分在真实模伸缩坐标仅偏离常标签一份平方可积波的情形。两项必须合用。

由[源式 (2)](source.md)，$p^2Q(p)$ 非减，故只须在 $\mathscr B=\sup p^2Q(p)<\infty$ 下证明 $Z=0$。逆向用 02 尺度判据、零动量 (1) 和[能量等号 (2)](../pencil/energy.md)。

## 用迹列测偶偏振的外侧

采用两偏振稿的 $I_t,d_t,k_t$，记
$$
        R(r)=\|\mathbf1_{\Lambda>r}Z\|^2,\qquad
        d\alpha(\lambda)=\Re\langle Z,E_\Lambda(d\lambda)d_t\rangle
                   \qquad (\lambda>0).
$$
这里 $E_\Lambda$ 为长度谱投影。$R(r)\le C/r$。关键是精确的线性公式
$$
   \boxed{\quad d\alpha(r)=(-R(r)+e(r))dr,\qquad
      e(r)=\Re\langle\mathbf1_{\Lambda>r}Z,k_t(r)\rangle,\quad
            |e(r)|\le\sqrt{\mathscr B R(r)} .\quad}                 \tag{2}
$$
确实若 $f$ 是正内紧支实光滑测试，向量
$$
    I_t f-\int_0^\infty f(r)k_t(r)dr
       = f(\Lambda)d_t+Z\int_0^\Lambda f(r)dr
                   -\int_0^\infty f(r)\mathbf1_{\Lambda>r} k_t(r)dr
$$
仅支在 $\Lambda\ge\inf\operatorname{supp}f>0$。在积分处取等端点不影响向量。左边属于 $|S|=2$，因为整锥的标准投影、固定伸缩坐标中的静止角分解、以及楔反酉都保留这一对行，故 $k_t(r)$ 也如此。在这份支撑上 $Z$ 等于一枚普通 $S=0$ 的迹波 $-J_\ell H_0(\epsilon m)/2$ 的限制，见 02 零动量 (1)。因而用 $Z$ 配对整份向量得零。对右边逐项配对，得 (2)。这里不曾声称 $\mathbf1_{\Lambda>r}$ 与自旋对易。

## 两次计算同一量

记 $d\rho_Z$ 为正长度上 $Z$ 的平方测度，省去推前到 $\lambda$ 的记号，令
$$
 \begin{gathered}
    B(p)=\Re\langle Z,\nu(p)Z\rangle,\quad x=p\lambda,\quad
    g(x)=1-(1+x)e^{-x},\\
    F(p)=\int \min(x^2,1)d\rho_Z,\qquad
              F(p)\le Cp .
 \end{gathered}
$$
末项由 $R(r)\le C/r$ 分层。$B(p)$ 与缺口向量 $B_p$ 不同。由 02 零动量 (5) 的第一式，
$$
       2B(p)=p^2\Re\langle Z,\Lambda^2 Z_p\rangle .
$$
确实先配同一迹列 $-J_\ell H_0(\epsilon m)/2$，普通范数 $O(\epsilon^{-1/2})$。在 $\Lambda\le C\epsilon$ 两个被测向量都是 $O_p(\epsilon^{3/2})$，由 $|\nu(p)|\le p^2\Lambda^2/2$ 和平方尾上盖。$Z$ 自己在此小带的配对用二幂和同样可去。大端用零动量 (2)。

用两偏振稿 (3)，其中奇偏振与 $Z$ 在每个长度带上反射正交。由 (2) 得
$$
 \begin{aligned}
  2B(p)
    &=\int x^2 e^{-x}d\rho_Z
          +p^3\int_0^\infty r^2 e^{-pr}R(r)\,dr
                                +O(\sqrt{\mathscr B F(p)})\\
    &=2\int g(x)d\rho_Z+O(\sqrt{\mathscr B F(p)}).
 \end{aligned}                                                       \tag{3}
$$
第一行中 $e(r)$ 项用 $\sqrt{R(r)}\le\sqrt{F(p)}/\min(1,pr)$。对于内侧波的积分余项，直接用
$$
        \|\mathbf1_{\Lambda<r}(p\Lambda)^2 Z\|
              \le (pr+(pr)^2)\sqrt{F(p)}
$$
及 $\|k_t(r)\|\le\sqrt{\mathscr B}$ 后积 $p e^{-pr}dr$。这些上盖也允许从内紧段恢复 (2) 的加权积分。第二行用 Tonelli 及
$x^2 e^{-x}+\int_0^x y^2e^{-y}dy=2g(x)$。

另一方面，按特征面稿 (7)，换轴酉的普通范数与质量图两式相加，因 $|1-z|^2+1-|z|^2=2\Re(1-z)$，得到
$$
       2B(p)=\int\big(g(x)^2+x^2e^{-2x}\big)d\rho_Z
                       +o(1)(1+\sqrt{F(p)})\qquad (p\to\infty).
                                                                    \tag{4}
$$
两份主项的平方根均为 $O(\sqrt{F(p)})$。没有将无界量的根号外误差直接平方为小量。

## 去掉零端奇性

(3) 减 (4)，得到严格正的核
$$
   2g(x)-g(x)^2-x^2e^{-2x}=1-(1+2x+2x^2)e^{-2x}
                         =4\int_0^x y^2 e^{-2y}dy .
$$
它在 $x>0$ 与 $\min(x^3,1)$ 两侧可比。因此对充分大 $p$ 有
$$
      H(p):=\int\min((p\lambda)^3,1)d\rho_Z
                       \le C_X(1+\sqrt{F(p)}).                     \tag{5}
$$
小端少的一阶不能直接丢弃。按 $x$ 取第一个使 $2^n x\ge1$ 的非负整数，得
$$
      F(p)\le4\sum_{n\ge0}2^{-2n} H(2^n p).
$$
令 $A(p)=\sup_{t\ge p} p F(t)/t\le Cp$。任意 $t\ge p$ 在刚才的和式用 (5) 及 $F(2^n t)\le 2^n(t/p)A(p)$。乘 $p/t$ 再取上确界，因 $\sum 2^{-3n/2}<\infty$，有 $A(p)\le C'_X(1+\sqrt{A(p)})$。故 $F(p)$ 在高端一致有界。单调收敛即得 $Z$ 是普通向量。

最后，特征面稿 (7) 第二行右端由支配收敛趋零，左侧平方在 $0<p<R$ 上的平均趋于
$$
            \int(\mu_\omega\otimes\mu_\omega)\{x\ne y\}\,
                                      d\rho_Z(\omega).
$$
若此量为零，条件概率只能是单点，质心为零又迫使方差为零。这与正长度矛盾，故 $Z=0$，证 (1)。

## 版本与界限

* 本批整锥余谱、两偏振、特征面 Git blob 依次为 `23e7675b`、`30634546`、`7a29a05e`，前一批谱分解见提交 `44692546`。02 零动量与尺度判据为 `404f95dc`、`86173a92`。本端源式、能量等号为 `b6e230c7`、`cc8c6d37`。上游完整换轴与精确内部质量型沿用[严格正定稿末节](strict.md#所用版本与边界)的版本。
* 所得 $\mathscr B<\infty$ 的单切线充分条件严格按原尺度、高频总量使用。一般剪切谱上盖只给 $Q(p)=O(1/p)$。尚未证明各枚实际切线都有 $\mathscr B<\infty$，也未控制非标准余谱的总量或标准偏振偏离常值的全质量积分。没有取得无条件 Comparator C。
