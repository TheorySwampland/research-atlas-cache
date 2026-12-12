# 任意切线的归一双迹式

复用[双迹式](ward.md)所引分离插入、局部平移、小球通量、小壳代表和单镜奇输入，以及[任意角动量 (1)](../../../20261211-scale-rigidity/mirror/boost.md)。本页和后续[绝对估计](control.md)去掉短距固定点及 $w$ 的任何速率要求，不使用应力后裔或向固定点的谱比较。所有陈述以相应原题手稿为候选前提。

设 $y=re$，$e$ 单位，$O=X(-y/2)X(y/2)$，$K=K_X(r)$，所有点在欧氏分离区。记
$$
 \begin{aligned}
     h(x;y)&=\frac{\langle\Theta(x) O\rangle}{K},\\
     U_c(x,u;y)&=\frac{\langle\Theta(x)\Theta(u)O\rangle}{K}
                        -b_X(|u-x|)-h(x;y)h(u;y),\\
     b_X(t)&=\langle\Theta(0)\Theta(te)\rangle,\qquad
     w(t)=t^3\|E_X[\Theta(0)\mid\mathcal E_t]\|_2 .
 \end{aligned}
$$
这里的归一不要求 $O$ 定义正概率。取 $z=e+i n$，其中 $n$ 是垂直 $e$ 的单位向量。记 $p_x=z\cdot x$。以 $\partial$ 表 $r\partial_r$。定义偶次 $\ell\ge0$ 的有限量
$$
       B_\ell(r)=\int\left[(p_x/r)^\ell-2^{-\ell}\right] h(x;y)\,d^3x
                                      +2^{-\ell}\partial\log K_X(r).
$$
积分按球形截断，$\ell=0$ 时只取末项。对偶数 $\ell\ge2$ 写
$$
   J_\ell^c(r)=\frac1{2 r^\ell}\iint
             (p_u^{\ell-1}-p_x^{\ell-1})(p_u-p_x)
                          U_c(x,u;y)\,d^3x\,d^3u .
$$
有限处用对称后的全权，在无穷端先作角积分再按两半径分层求和。则
$$
       \boxed{\quad
            (\partial+\ell-1)B_\ell(r)
                   -\tfrac{\ell-1}4 B_{\ell-2}(r)=J_\ell^c(r)
                      \qquad(\ell=2,4,\ldots).
            \quad}                                                   \tag{1}
$$
在 $B_\ell$ 末项的 $\partial\log K_X$ 上同时加任意常数也成立。这个自由度对应磁腿的共同接触。各 $J_\ell^c$ 的实际二次上盖见[下页 (1)](control.md)。

## 先固定第一枚迹

对 $x$ 远离两磁点有
$$
 \boxed{\quad
     A(x)\cdot\nabla_x h+2p_x\partial h
           =-2\operatorname{pv}\!\int (p_u-p_x)U_c(x,u;y)\,d^3u ,
     \qquad
      A(x)=(|x|^2-r^2/4)z+\tfrac12(z\cdot y)y .
     \quad}                                                         \tag{2}
$$
主值只对 $u=x$ 以球形去截断。用[特殊共形速度](ward.md#特殊共形速度)的同一 $v$ 和截断。此时在带有固定点迹的 Ward 公式中减掉 $h(x;y)$ 倍的两磁公式，然后除以 $K$。磁小环出现的未知系数 $q_\epsilon$ 在分子分母之间消去，不取其极限。具体地按[小球通量 (7)](../../stress/trace.md#小球通量)各自取一对同尺度磁概率窗，外部另有 $\Theta(x)$ 时先把它替换为固定小球的壳代表。两次的 $q_\epsilon$ 用同一固定参考外窗标定，残差有正幂。收缩磁窗趋点可先在保留的磁小环以外取分离极限，或取宽 $\epsilon^2$。后者在外区核中的代价由[点导数界](../../local/point.md)每层支付 $O(\epsilon^2/l)$，其中 $l\ge c\epsilon$ 为该环到磁点的距离，求和趋零。

小环谐波的处理说明如下。先取两磁窗趋点，固定第一枚迹小环与大截断。当 $u$ 距某个磁点为 $t\ll1$ 时，用[奇行列式 (6)](../../stress/trace.md#磁方向的秩一比较)于内端 $\Theta(u)X$ 和 $X$、外端 $\Theta(x)X$ 和 $X$，局部代表的半径为 $t$ 的小固定倍数，给
$$
     \left|\frac{\langle\Theta(x)\Theta(u)O\rangle}{K}
                          -h(x;y)h(u;y)\right|
                    \le C_{x,y} t^{-3+\zeta}
$$
对某个 $\zeta>0$ 成立。两内磁单位被行列式的传递因子抵消。因此去磁端截断后迹积分在这里绝对收敛。该论证在两磁概率窗宽远小于 $t$ 时相同。小环截断导数的非纯迹部分按上一段抵消，二次速度产生的额外小环有 $O(\epsilon)$ 的费用，由奇传递上盖。

再送第一枚迹的环宽到零。截断导数与中心迹之积的一次范数为 $O(l^{-2})$，其中 $l$ 为环宽。它是关于 $z$ 的极向量，翻号偶，[单镜奇 (1)](../../fold/vector.md)给 $O(l^{2\alpha-1})$ 的配对上盖，$2\alpha>1$。两磁公式本身在此处无奇点。剩下 $u$ 在 $|u-x|\asymp l$ 的纯迹部分，权含 $p_u-p_x$。先以 $x$ 为心作带此权的角积分。两枚迹仍给向量，带体积、一次权后一次范数 $O(l^{-2})$，同一镜奇估计保证主值存在。减去 $b_X(|u-x|)$ 在每层球面为零，$h(x)h(u)$ 在此处光滑。大端只有一次权，按[偶混合](../../field/base.md#任意局部函数)由 $R^{1-2\alpha}$ 控制。其余几何换算同[双迹式 (4) 后](ward.md#特殊共形速度)，商的导数不再带磁维数项，即得 (2)。

## 磁腿的共同常数

取光滑径向 $\chi$，单位球内为一，二倍球外为零。置
$$
       \lambda_\epsilon(v)=\chi(v/\epsilon)
                   +\frac{v}{3}\cdot\nabla_v\chi(v/\epsilon),\qquad
       \eta_\epsilon(x)=1-\lambda_\epsilon(x-y/2)
                              -\lambda_\epsilon(x+y/2).
$$
$\epsilon$ 对固定的 $r$ 正内紧段充分小，两孔不相交。大截断可独立放开。对每个 $\ell$，在该紧段上一致地有
$$
  \begin{aligned}
      C_{\ell,\epsilon}(r)
           &:=\int p_x^\ell\eta_\epsilon(x)h(x;y)d^3x,\\
      r^{-\ell} C_{\ell,\epsilon}(r)
           &=B_\ell(r)+2^{-\ell}\,2q_\epsilon+o(1).
  \end{aligned}                                                     \tag{3}
$$
确实，先取 $\ell=0$。用[小球通量 (7)–(8)](../../stress/trace.md#局部伸缩的总和)的局部伸缩速度，保留迹部分而不把它置零。大截断按一般偶混合消失，两个小环去无迹项后余下的纯迹权正是 $\eta_\epsilon$。无迹项在两磁内点的系数均为 $-q_\epsilon$，得到 (3) 的 $\ell=0$ 式。这里同样不要求 $q_\epsilon$ 有极限。任一 $\ell$ 只须从 $p_x^\ell$ 减去 $(r/2)^\ell$，差在两磁点为零，且 $h$ 至多按近距离 $l^{-3}$ 增长，由近迹和近磁合成的奇通道上盖。无穷端各球谐用[任意角动量 (1)](../../../20261211-scale-rigidity/mirror/boost.md)即可。

## 递推中的孔边

对 (2) 乘 $\chi(x/R)\eta_\epsilon(x)p_x^{\ell-1}/2$，在 $x$ 和 $\log r$ 上分部，后者先取光滑紧支测试。与[双迹递推](ward.md#调和矩递推)相比，要多消去一阶孔边误差。对 $p=\pm y/2$ 及 $v=x-p$，精确地
$$
          A(p+v)-2p_x p
             =2(p\cdot v)z-2(z\cdot v)p+|v|^2 z .
$$
前两项与 $v$ 正交，故在径向的 $\eta_\epsilon$ 上，组合导数
$A\cdot\nabla_x+2p_x\partial$ 至多 $C\epsilon$。这比只用两端速度相同多一阶。乘 $|h|\le C\epsilon^{-3}$，孔边体积积分仍趋零。大环导数按双迹递推的各阶角动量估计消失。

右侧先在 $|u-x|>\rho$ 取同一径向截断，再用两迹对称性。权变成
$$
       \frac1{2r^\ell}
       [\chi(u/R)\eta_\epsilon(u)p_u^{\ell-1}
          -\chi(x/R)\eta_\epsilon(x)p_x^{\ell-1}](p_u-p_x) .
$$
此时近双迹碰撞多出一份相对距离。对固定 $R,\epsilon$ 先去掉 $\rho$，再去大截断和磁孔，由[下页的联合估计](control.md)得 $J_\ell^c(r)$，在 $r$ 正内紧段一致。于是左侧为
$$
        (\partial+\ell-1)(r^{-\ell}C_{\ell,\epsilon})
                     -\tfrac{\ell-1}4 r^{2-\ell} C_{\ell-2,\epsilon}.
$$
代入 (3) 时，$q_\epsilon$ 与 $r$ 无关且两个系数精确相消。由分离核连续性及积分的共同截断上盖，右端连续，故 (1) 从分布式提升到逐点式。
