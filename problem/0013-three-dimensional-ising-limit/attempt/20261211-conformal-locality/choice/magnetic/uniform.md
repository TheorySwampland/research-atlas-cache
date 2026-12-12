# 只在一个齐次正场中读取一枚窗的偏斜

取[单窗稿](window.md)的处处正 Schwartz 窗 $F$，$X_R(f)=b_R\sum_i f(i/R)\sigma_i$，$u_R=R^3b_R\asymp1/g_R$。以下 $H$ 是真实均匀正磁场，$E_H$ 取对应的临界温度原格 Gibbs 律。记

$$
      m=m(H)=E_H\sigma_0,\qquad s=(Hm)^{-1/3},\qquad
      W_R=X_R(F),\qquad I=\int F .
$$

用[正场比较 (3)](../../../20261211-tangent-uniqueness/scale/spectrum.md)，$H\asymp b_s,\ m\asymp g_s,\ m/H\asymp\chi_s$。故 $R\to\infty$ 时 $R/s\to0$ 与 $H/b_R\to0$ 等价。以下不指定相对速度。

## 判据

用同一份正场下单个实变量的矩母函数 $M_{R,H}(z)=E_H e^{zW_R}$。定义

$$
 A_{R,H}(t)=
       \frac{I}{2E_H W_R}\log\frac{M_{R,H}(t)}{M_{R,H}(-t)},
 \qquad
 B_{R,H}(\theta)=
       \frac I{E_H W_R}\arg M_{R,H}(i\theta)
$$

相位用零点附近的连续分支。分母 $E_H W_R$ 严格正。若 $X_R$ 在零场沿某一列收敛到 $X$，则对任意 $H=H_R>0$ 满足 $R/s\to0$，有

$$
 \boxed{\quad
  A_{R,H}(t)\longrightarrow L_X(tF)\quad(t\in\mathbb R),\qquad
  B_{R,H}(\theta)\longrightarrow -i L_X(i\theta F)
                     \quad(|\theta|\le\theta_0).
       \quad}                                                        \tag{1}
$$

$L_X$ 是[远端磁响应](../../../20261211-tangent-uniqueness/transport/charge.md)及其解析延拓，$\theta_0>0$ 可统一选定。特别地，以下各项等价。

1. Comparator C 成立。
2. 对某组趋向零的非零频率 $\theta_j$，每个固定 $j$ 的 $B_{R,H}(\theta_j)$ 在 $R\to\infty,\ R/s\to0$ 时有唯一极限。
3. 对某组趋向零的非零频率 $\theta_j$，每个固定 $j$ 在**同一正场**下的
   $$
             B_{R,H}(\theta_j)-B_{R',H}(\theta_j)\longrightarrow0
   $$
   只要求 $H\downarrow0,\ \min(R,R')\to\infty,\ \max(R,R')/s\to0$。
4. 在任一预定正序列 $H=H_R$ 满足 $H_R/b_R\to0$ 下，$A_{R,H_R}(t_j)$ 的半径振荡为 $o(n_j)$。这里 $t_j,n_j$ 完全按[单窗稿](window.md)预定。

第 4 项可只要求某一份这样的正序列。第 3 项甚至可将 $H$ 限在任一预定趋零序列上，$R,R'$ 在所给限制内自由选择。这使第二条网格列可以用同一份真实有场态的第二个放大倍率读出。无需比较两套不同的外场定标。

## 弱齐次磁响应

以下实际证明任意非负 Schwartz 窗及复参数紧集上的展开。对有限支撑读数 $V$ 记

$$
        \ell(V)=\lim_{|y|\to\infty} E_0[V\sigma_y]/G(0,y) .
$$

对 $V=e^{z W_R}$ 用在同心二幂盒截断窗后的极限定义。对任意固定 $T$ 和某一 $\eta_1>0$，一致有

$$
     M_{R,H}(z)= M_{R,0}(z)
          +m\,\ell(e^{z W_R})+O_T\big(u_R m (R/s)^{\eta_1}\big),
               \qquad |z|\le T,\quad 1\ll R\ll s.                 \tag{2}
$$

特别是 $\ell(e^{zW_R})/u_R$ 在所有复紧集上一致有界。下面说明误差。

### 内场的移去

记 $H_{\rm out}$ 为删除 $Q_l$ 中全部背景场以后余下的非负场，$R\ll l\ll s$。先取 $F$ 的非负截断窗 $F_0\le F$，支在半径 $r/R$ 的盒内，$R\le r\ll l$，$V=e^{zX_R(F_0)}$。有

$$
 \begin{aligned}
 |E_H V-E_{H_{\rm out}}V|&\le C_T H u_R\chi_l,\\
 |E_{H_{\rm out}}\sigma_0-m|&\le C H\chi_l .
 \end{aligned}                                                       \tag{3}
$$

第二式用 GHS。对第一式将指数按 $z$ 展开，所有系数的两份期望之差非负，由非负场下 GKS。故只须考虑 $z=T$。沿实际倾斜强度从零积分至 $T$，两份对数矩母函数导数的差由 GHS 至多为 $b_R\sum_i F_0(i/R) H\sum_{j\in Q_l}G(i,j)$，内和对支撑内每站至多 $C\chi_l$。两份矩母函数均由 $\exp(C_T(1+u_R m))$ 上盖，再用 $u_Rm\le C$ 即得。所有齐次背景都可以先截在大盒内再送极限。

### 外场只留一份磁化

由[有号磁投影 (2)](../../../20261211-tangent-uniqueness/higher/signed.md)，取外端为截断后背景的归一倾斜密度，一阶绝对矩为一。令截断范围趋于无穷得到

$$
 \left|E_{H_{\rm out}}V-E_0 V-\ell(V)E_{H_{\rm out}}\sigma_0\right|
              \le C_T (g_l/g_r)(r/l)^\epsilon .                     \tag{4}
$$

原格磁化的比较在此处须用 $\ell(V)=O_T(u_R)$，而非随 $r/R$ 恶化的局部粗界。为此按 $A=1,2,4,\ldots$ 切到半径 $AR$，相邻两份指数在零场的 $L^1$ 差至多 $C_{T,N} A^{-N}$，任意 $N$ 皆可。这可直接用 $|e^{z x}-e^{z y}|\le T |x-y|(e^{T|x|}+e^{T|y|})$，Cauchy 及 Schwartz 尾的二阶矩界。后者由归一化格上二点局部可积上盖和远处有界性对尾窗积分。每个局部差的 $\ell/u_R$ 范数代价至多 $C A^d$ 乘上述一阶绝对矩，$d<3/4$ 如[单窗稿](window.md)。求和即给所需界，也给截断尾在 $\ell/u_R$ 上的任意负幂控制。相同的尾窗去除在 $E_H$ 下仍有 $C_{T,N}A^{-N}$ 费用，由 GHS 及 $u_Rm\le C$ 得到有场二阶矩与指数矩的同类上界。

将 (3)、(4) 和单点磁化误差除以 $u_R m$。两类费用为

$$
                C_T\left[(l/s)^{3-2d}
                                +(r/R)^d(s/l)^d(r/l)^\epsilon\right],
$$

其中已在第二项保留 $g_R/g_r\le C(r/R)^d$ 的因子。设 $x=R/s$，取 $l=s x^\alpha,\ r=R x^{-\alpha}$，$\alpha>0$ 足够小。第二项成为 $O_T(x^{(1-2\alpha)\epsilon-2\alpha d})$，指数为正，第一项同样是正幂。取整不影响常数。去掉外尾的费用除以 $u_Rm\gtrsim x^d$ 后仍可取任意固定正幂，截断窗可在二幂半径取整。得到 (2)。

## 识别相位与实强度

沿任一零场切线，$M_{R,0}(z)\to E e^{zX(F)}$，$\ell(e^{zW_R})/u_R\to\mathcal L_X(e^{zX(F)})$，在复紧集上一致。前者由指数矩，后者对固定截断窗由[磁响应稿 (3)](../../../20261211-tangent-uniqueness/transport/charge.md)传递，再用上节的可和尾部。两者是整函数，前者在实轴严格正，且在零点的统一小复圆盘内模至少 $1/2$。两者之比即 $L_X(zF)$。零场分母为偶、分子为奇，并有实 Taylor 系数。

由于 $E_H W_R=u_R m(I+o(1))$，且 $u_Rm\to0$，(2) 先在实轴取对数奇部，再在纯虚轴取虚部对数，就得 (1)。知道一列趋零频率上的相位极限即通过解析唯一性确定实轴上全部 $L_X(tF)$，可直接交叉相乘避免零点。由[单窗恢复](window.md)得到切线唯一。第三项应用于任意两条给出切线的半径列，在每一对半径以后另取充分小的同一 $H$ 即可。第 4 项直接用 (1) 与单窗判据。以上尚未证明跨宽度的实际相位误差趋零。
