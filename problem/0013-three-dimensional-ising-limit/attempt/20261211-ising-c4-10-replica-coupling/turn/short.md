# 一枚非零步长和短磁波的一阶读数

ising-max-10，Lacia。题定三维最近邻单位耦合、精确临界、零场无限体积自由态。固定任一枚实际切线 $X$，增广网，采用[有限相位 (1)–(4)](compress.md)、[共轭相遇](triangle.md)（41b9c1b0、a756792e）和 t16w [端点主项 (3)](../../20261211-conformal-locality/light/slope.md#首项的证明)（Git blob 88134b83beec）及其候选输入。$H=M^2,\ Q=\Lambda^2$，$U_t=e^{-tH}\Phi,\ n(t)=\langle\Phi,U_t\rangle$，$\Pi$ 是内部单磁空间投影。这里 $Q$ 在测量之前不压缩。

## 结论

任取一次
$$
          0\ne c\in\mathbb C,\quad \Re c\ge0,\qquad
          \theta=(1+c)^{-1},\qquad T_t=e^{-cQ/(4t)} .
$$
则
$$
 \boxed{\qquad X\text{ 整场伸缩固定}
   \quad\Longleftrightarrow\quad
      \Pi T_t U_t\in\mathbb C U_{\theta t}
                      \quad (t>0).\qquad}                           \tag{1}
$$
比例可逐次任取，$t$ 可只取有正内聚点的集合。特别可取**一枚正实步长**，无需[第二个步长](real.md)。在以下一阶检验中，$s,t$ 均取正实。定义
$$
 \begin{split}
   B(s,t)&=\frac{1}{s}\left(
      \frac{\langle U_s,T_t U_t\rangle}{n(t)}
                      -\frac{n(s+\theta t)}{n(\theta t)}\right),\\
   L(t)&=-n'(t)/n(t).
 \end{split}
$$
复分母的零点略去。若沿同一列 $s_j\downarrow0$，$B(s_j,t)\to0$ 对有正内聚点的一组 $t$ 成立，则**已经**有 $n(t)=n(1)t^{-\delta}$。所以当 $c>0$，(1) 的投影条件可改为上述短波条件加上在某个 $t>0$ 的
$$
                  \langle U_t,T_t U_t\rangle\le n((2+c)t).          \tag{2}
$$
在此版本，短波条件本身只识别二点。

## 端点的一阶信息

记 $A_X(s)=\langle Z_X,Q U_s\rangle/(4s)$，$Z_X$ 为低质量相容代表。按端点主项 (3)，当 $s\downarrow0$ 且固定 $t>0$，
$$
       \langle U_s,Q U_t\rangle
                      =4s A_X(s)n(t)+O_t(s^{1+\eta/2})
$$
其中 $\eta>0$，配对取实，由楔实结构。$A_X(s)$ 一致有界。另一方面 $|e^{-z}-1+z|\le |z|^2/2$ 于右半面，有限相位稿所用的余弦分片给
$\|Q^2 U_s\|\le C s^2 h_X(s^{-1/2})=O(s^{2-\delta_+/2})$。余项放在短腿，得到某个 $\epsilon>0$ 使
$$
    B(s,t)=L(\theta t)-L(t)-\frac{c}{t}A_X(s)+O_{c,t}(s^\epsilon).
                                                                    \tag{3}
$$
若 (1) 右边成立，则两边先用 $U_s$ 配对取 $s\downarrow0$，得比例为 $n(t)/n(\theta t)$，相应 $n(\theta t)\ne0$。从而 $B$ 恒零。

仅假设所述一阶条件。取共同列上一份极限 $A_X(s_j)\to D\in\mathbb R$。事实上一个有效 $t$ 就使原列收敛。设 $G(z)=L(z)-D/z$，按右半面上的亚纯函数读。由 (3) 和唯一性
$$
              G(\theta z)=G(z)
              \quad(\Re z,\Re(\theta z)>0).
$$
共轭给 $\bar\theta$ 的同一等式。对每个 $t>0$ 两次相接得 $G(|\theta|^2 t)=G(t)$，可先作亚纯恒等，不需穿过复零点取对数。因 $|\theta|<1$ 且 $G(t)=O(1/t)$ 于实正轴，反复向大时间取值即得 $G(t)=0$。于是 $n(t)=n(1)t^{-D}$。由滑动幂，$D=\delta\in[\delta_-,\delta_+]$。

## 回到整场

(1) 的比例现在恒为 $\theta^\delta$，由有限相位稿 (1) 即得。若 $c>0$，在已知纯幂后 (2) 单独由[一个长度谱数](triangle.md#一个长度谱数)的参考长度比较给出整场固定。确实以 $p=c/(4t)$ 比较同一个正权 $e^{-pQ}$，对照值为 $n((2+c)t)$，取等迫使全部长度门槛在一枚处处非零的参考波上交织。反向固定点上 $U_t=n(t)e^{-Q/(4t)}Z_X$，各式立即成立。

若取全体实际切线，(1) 右边只需共同一次 $t$，其余由换单位。还没有在一般切线上得到这份方向条件或短波条件。沿用[全格距归约](../predict/single.md#对题面量词)。
