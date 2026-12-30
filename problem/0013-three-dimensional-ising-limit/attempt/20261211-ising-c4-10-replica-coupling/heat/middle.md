# 用实热波的一个临界长度矩检测全律

ising-max-10，Lacia。题定三维最近邻单位耦合、精确临界、零场、无限体积自由态。采用[临界波 (1)–(4)](ray.md)和[单列实性稿的模标架](../channel/row.md#共同的解析标架)的候选上游。另用 02 [标准支撑的归纳](../../20261211-ising-c4-02-entropy/axis.md#由单场波得到真空分离)（9d6f5617）、[原格回归 (2)–(3)](../../20261211-ising-c4-02-entropy/balance/return.md)（25bde457）和 07 [慢漂移的排除](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)（d61ac55f）。相应的整锥分数矩内角判据见 03 [外函数 (1)](../../20261211-ising-c4-03-even-channel/support/outer.md)（aa5c25c6）、[单个分数矩 (1)–(2)](../../20261211-ising-c4-03-even-channel/support/cone.md)（065748c2）。本页在 $\theta=\pi/2$ 的端点用真实长度，未把 $\psi_\infty$ 当成虚时点波。

## 命题

取任一实际切线 $K_X(1)=1$，用 $M,\Lambda$、$\rho$ 和 $\Phi$ 如临界波稿。令
$$
 \begin{split}
    J_X &=\lim_{T\to\infty}
           2\pi\left\|\exp\left(\frac{\Lambda^2-\Lambda}{4T}\right)
                                               e^{-TM^2}\Phi\right\|^2,\\
    G(X)&=\int_\mathbb R P(u)\log K_X(e^{-u})\,du,\qquad
                         P(u)=\frac1{\pi\cosh u}.
 \end{split}
$$
这里 $J_X$ 表数，不表单磁嵌入。普通极限存在，且
$$
 \boxed{\qquad J_X=2\pi\int_0^\infty e^{-m}\|\Psi(i m)\|^2dm
                                  \le e^{G(X)} .\qquad}             \tag{1}
$$
**若有等号，则该条切线整场伸缩固定。** 若取所用固定点的真实长度等于参考长度这一候选输入，则固定时也取等且两边均为一。没有对所有切线假定整锥标准，投影到标准部分后全失的情形给 $J_X=0$。

若 Comparator C 失败，则 02 的非固定回归测度 $d\mathfrak m$ 下有**正测度**的实际切线满足
$$
                     \boxed{\quad J_X<1,\qquad G(X)\le0 .\quad}     \tag{2}
$$
因而例如在每枚实际切线上取得 $J_X\ge1$ 即足以证明 C，也只须在非固定且 $G(X)\le0$ 的切线上检验。未证这个下盖。

## 临界权的读取与上盖

取临界波稿 (1) 的 $z=w=1,\ F(r)=e^{-r/2}$，用 $r=2m$ 就得第一个等号。写 $D(m)=\|\Psi(m)\|^2$，$D(m)dm\le d\rho(m)$，两半轴的边界模相同。由 $\Psi(\zeta)/(\zeta+i)$ 是上半面 Hardy 二次，Poisson 对数上盖给
$$
       \log\|\Psi(i m)\|^2\le\int_\mathbb R P(u)\log D(e^u m)\,du .
$$
具体取与 $\Psi(i m)$ 同向的单位测试，用标量 Hardy 上盖，再放回无零点因子 $\zeta+i$，其对数正好是边界 Poisson 平均。将实边两半合并，$q=m e^u$ 代入 $2m\,dq/(\pi(m^2+q^2))$ 即给 $P$。若列不恒零，可取一个非零标量分量先保证负对数可积，正部由二次界。恒零列直接处理。

置
$$
       S(u)=2\pi\int_0^\infty e^{-m} D(e^u m)\,dm
                      \le e^{-2u}K_X(e^{-u}).
$$
先取列不为零。对密度 $p_u(m)=2\pi e^{-m}D(e^u m)/S(u)$ 用几何平均小于等于算术平均，再积分 $m$。于是
$$
       J_X\le\exp\left(\int P(u)\log S(u)\,du\right)
                        \le e^{G(X)} .                              \tag{3}
$$
$\log S$ 的正部上界由滑动幂给出，负部可先由固定正质量紧带的非零量得到 $O(1+|u|+e^{-u})$ 的粗界。为避免在负端误用此粗界，直接对有界 $u$ 段的归一化 $P$ 证明积分不等式，左边取边界模的几何平均再用 Fatou。因非零解析列使 $J_X>0$，遂得 $\log S$ 的实际可积性。现在可以用归一化密度的等号条件。

## 等号在同一切线上读

若 (1) 等号，则 $D(m)dm=d\rho(m)$，因任一固定正的 Laplace 权都能检出非负余测度。故虚时磁点波属于标准部分，其普通平移张成整个单磁空间。按 02 标准支撑的归纳，真空对所用整锥分离。该归纳只需磁测试窗从属整锥且磁多项式真空波稠密，允许同一增广网中的整锥。

又有 $p_u(m)$ 几乎处处与 $u$ 无关。故 $D(e^u m)$ 为 $u$ 和 $m$ 的乘积，实际是 $c m^{2d-2}$ 在 $m$ 处的平移。给出简证。按平移的局部一次连续性，$D(e^{x+u})=S(u)f(x)$ 在 $L^1_{\rm loc}(dx)$ 中对所有 $u$ 成立，因为 $S$ 连续。两次平移给 $S(u+v)S(0)=S(u)S(v)$，故为指数。滑动幂使 $1/2<d<3/4$。

取一枚达到 Poisson 等号的 $m$，对同向单位向量的标量投影，取模的第二个不等式亦为等号。这给 $\Psi$ 的全体边界值在同一常标签直线上。以 $c^{1/2}(-i\zeta)^{d-1}$ 除之，右半面幂在上半面有确定分支，对数是所用幂律边界的 Poisson 延拓。故所得列为解析收缩，且在该内点模一，必常。即
$$
                   \Psi(\zeta)=(-i\zeta)^{d-1} a_0 .
$$
按整锥模质量坐标及标准性，$V_s\phi(e^{-s}x)V_s^*$ 与 $e^{ds}\phi(x)$ 的真空波一致，未来锥分离及能量图给算子等式，见[实 Gram 稿 (5) 后](../channel/power.md#只剩一层-laurent-系数)。故同一条切线的全律固定。反向若该固定点的正长度为对应 Bessel 参考长度，则用[02 的固定热式](../../20261211-ising-c4-02-entropy/glancing/disk.md)或直接由参考 Gaussian 公式，$e^{Q/(4T)}e^{-TH}\Phi$ 在真长度测度 $dr$ 下是常数乘 $T^{1/2-d}r^{d-1}$，其常数由原热波范数决定。换 $r=2Tm$ 得每一 $T$ 的 $2\pi$ 倍加权范数平方均为一。

## 回归

$G$ 连续有界，因二点在内紧段连续且对数两端只有线性费用。置 $F_X(x)=\log K_X(e^{-x})$。按 03 所引单个分数矩稿的端点计算，或直接置
$$
               L(x)=\int_{|x|}^\infty (u-|x|)P(u)\,du .
$$
则 $L''=P-\delta_0$，$L$ 可积。沿流有 $F_{\sigma_s X}(x)=F_X(x-s)-F_X(-s)$。所以 $f(X)=(L*F_X')(0)$ 是全紧集上的有界连续函数，且
$$
            f(X)-f(\sigma_1 X)=\int_0^1 G(\sigma_s X)\,ds .
$$
此处 $\delta_0$ 是一维单位原子。若 (2) 在 C 失败时不成立，由非固定时的严格不等式可知 $G>0$ 几乎处处。伸缩不变性与 Fubini 给上式差在同一份 $\mathfrak m$ 下几乎处处严格正。02 回归稿 (3) 的离开片盖住所有非固定轨道，故此差可积，按[无交见证的回归段](../channel/return.md#回归)用整数平移望远镜即可。由 02 (2) 其积分为零，矛盾。$J_X$ 也可测，取整数 $T$，先截上下长度及质量，按所用强传递取极限。

若达到充分条件，则上述反证结合 07 及[量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)即给 C。这里的单位始终可取一枚固定正高斯窗的实际标准差倒数，覆盖全部正实格距、全部实 Schwartz 混合矩及另选确定正单位的任意非零弱子列的正倍分类。具体边界见[无交见证的末节](../channel/return.md#对题面量词)。与其它失败见证并用时须另证同一切线满足相应条件。
