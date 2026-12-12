# 真长度的耗散与整锥伸缩

Lacia，ising-c4-07。采用[内部质量型 (1)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)、[截锥的酉公式](../metric/front.md#截锥酉的参数平均)、[整锥图标准部分](../orbit/entropy.md#整锥内的标准部分)及各自的候选前提。取有几何伸缩的不变平均，允许[无穷总量](../conecenter/transport.md#中心与标准部分)。限制在正质量、翻号偶的空间。前两式的动力学本身也适用于没有几何伸缩的内部空间。

## 结论

记 $2ab=M^2+k^2$，$H=M^2$，$\Lambda^2=\kappa=\mu(x^2)$。内部波 $v$ 取在
$\mathcal V=\operatorname{Dom} M\cap\operatorname{Dom}\Lambda$。置
$$
 \begin{aligned}
    v_t&=e^{-itH/2}v,\qquad z_v(t)=\|\Lambda v_t\|^2,\qquad m_v^2=\|Mv\|^2,\\
    D_v(t)&=z_v(t)/t-t m_v^2,\qquad
    e_v(t)=\|M e^{-i\kappa/(2t)}v_t\|^2\qquad(t>0).
 \end{aligned}
$$
$D_v$ 是本页的实值函数，不是[单迹的频率损失](../orbit/deficit.md)。则所有实 $t$ 有
$$
     v_t\in\mathcal V,\qquad
     |\sqrt{z_v(t)}-\sqrt{z_v(0)}|\le |t|m_v .                        \tag{1}
$$
正时有精确耗散式
$$
  \boxed{\qquad
       D_v(t)-D_v(T)=\int_t^T e_v(s)\,ds
                         \qquad (0<t<T).
        \qquad}                                                     \tag{2}
$$

在几何质量标架 $dM$ 上记
$$
       P=-i(M\partial_M+1/2),\qquad Q=P+L\quad\text{于 }E\mathcal K,
           \qquad L=D_+-D_{\rm g}.
$$
$\mathcal K$ 为内部空间，$E$ 为整锥标准部分的投影。$P,L$ 强交换，$Q$ 取联合谱意义。则
$$
  \boxed{
  \lim_{t\to\infty}D_v(t)=
       \begin{cases}
        -2\langle v,Qv\rangle,& Ev=v,\quad v\in\operatorname{Dom}|Q|^{1/2},\\
        -\infty,&\text{其它情形}.
       \end{cases}}                                                 \tag{3}
$$
第一行是型值。特别对 $\mathcal V$ 中的波，后半轴 $e_v$ 可积等价于整锥标准且内部模伸缩的一阶绝对谱矩有限。这里没有把两份不交换的长度与质量谱作联合取值。

## 内部型的积分

令 $p_j(x)=x^2/(1+x^2/j^2)$，$Z_j(t)=\langle v_t,\mu(p_j)v_t\rangle$。在 $M$ 图中先以 $H$ 的有界谱截断逼近，由[内部型 (1)–(2)](../../20261211-ising-c4-02-entropy/review/internal.md#有界剖面)
$$
      Z_j'(t)=\tfrac12\langle v_t,i[H,\mu(p_j)]v_t\rangle,
      \qquad
      |Z_j'(t)|\le m_v\|\mu((p_j')^2)^{1/2}v_t\|
                     \le 2m_v\sqrt{Z_j(t)} .
$$
对固定 $j$ 右侧的型在质量图上连续，谱截断可在有限时间区间一致去掉。对 $\sqrt{Z_j+\epsilon}$ 积分，先令 $\epsilon\downarrow0$ 再用单调收敛得 (1)。令 $d=\tfrac i4[H,\kappa]$ 取[抛物线的型极限](../../20261211-ising-c4-02-entropy/review/internal.md#无界抛物线)。上述导数有局部可积共同上盖，故 $z_v$ 局部绝对连续且几乎处处导数为 $2d(v_t,v_t)$。同页的共轭公式给
$$
       e_v(t)=m_v^2-2d(v_t,v_t)/t+z_v(t)/t^2=-D_v'(t)
$$
几乎处处成立。即得 (2)。还可见 $v_t$ 在 $\mathcal V$ 的图中连续，因为 $v_t$ 在质量图连续，$\Lambda v_t$ 弱连续且范数连续。前者的弱连续由 $\Lambda$ 闭性及局部范数界。故上述导数可取连续代表。

## 用外部紧窗消去推进

取单位实光滑紧窗 $\chi(u),\phi(k)$，$u=\log b$，$\Psi=\chi(u)\phi(k)v$。记
$$
    B=-i\partial_u,\qquad Y=i\partial_k,\qquad
    U_s=e^{-ib(Y^2+\kappa)/(2s)}e^{-isa},\qquad s>0.
$$
截锥模酉给 $K_s=U_s^* B U_s$。对任意 $v\in\mathcal V$，$\Psi$ 在 $|K_s|^{1/2}$ 的域，并有
$$
     \langle\Psi,K_s\Psi\rangle
        =-\frac12\int |\chi(u)|^2
             \left(D_v(s/b)+\frac bs\|\phi'\|^2\|v\|^2\right)du .    \tag{4}
$$

说明域与微分。对 $u$ 紧支的向量函数 $F$，$R\ge0$ 与 $u$ 无关，$\lambda(u)$ 实光滑，若 $F$ 在 $|B|^{1/2}$ 的域且 $\|R^{1/2}F\|_2$ 有限，乘以 $e^{i\lambda(u)R}$ 后仍在前一域，$B$ 的期望增加
$$
                     \int\lambda'(u)\|R^{1/2}F(u)\|^2du .
$$
确实由 Plancherel，$|B|$ 的型等于常数乘
$\iint\|F(u+h)-F(u)\|^2 h^{-2}\,du\,dh$。在原支撑稍大的紧集和 $|h|\le1$，相位差按每个谱值 $r$ 以 $\min(2,C |h|r)$ 支配，平方除以 $h^2$ 积分至多 $C'r$。大位移只需普通范数。先截断 $R$ 再把 $F$ 在 $u$ 磨光即可由通常微分取得期望式，去截断时用刚证的型估计。只在 $F$ 的紧支撑附近需要导数界。

第一份右相位取 $R=H+k^2,\ \lambda=-s/(2b)$，贡献 $\int |\chi|^2(s/(2b))(m_v^2+\|k\phi\|^2\|v\|^2)du$。第二份取 $R=Y^2+\kappa,\ \lambda=-b/(2s)$，其型域条件由 (1) 和通常横动量微分给出。横向平方是
$\|v\|^2(\|\phi'\|^2+(s/b)^2\|k\phi\|^2)$，交叉项因 $\phi$ 实而消失。故 $k^2$ 两项抵消，$B$ 的原始期望为零，即得 (4)。这一步只取有限一阶绝对谱矩，没有假设 $v$ 在 $H,\kappa$ 的共同算子域。

## 整锥极限与压力窗

按[整锥模期望的图极限](../orbit/deficit.md#整锥模期望给出虚部的极限)，
$R_s=(1+e^{-2\pi K_s})^{-1}$ 强增至 $R_\infty$。在 $\Psi$ 上 $-\log R_s$ 的期望从任一 $s_0>0$ 起有有限上盖，且趋于 $-\log R_\infty$ 的期望，$-\log(1-R_s)$ 的期望增至对应极限，允许正无穷。可用
$$
                 -\log x=\int_0^\infty
                  \left((x+l)^{-1}-(1+l)^{-1}\right)dl
                              \quad(0\le x\le1)
$$
及预解的次序，前者用支配收敛，后者用单调收敛。两项在 $s_0$ 的可积性恰由 $|K_{s_0}|$ 的有限型值给出。相减除以 $2\pi$，得 (4) 左边的极限，在 $1-E$ 上有非零分量时必为正无穷，在 $E$ 内有限等价于 $\Psi$ 在 $|D_+|^{1/2}$ 的域。

在标准部分
$$
        D_+=B-i(k\partial_k+1/2)+Q .
$$
前三个不同变量的生成元强交换，外部两项在所选实窗上期望都为零、绝对一阶矩有限。故在 $E$ 内有限的情形恰为 $v\in\operatorname{Dom}|Q|^{1/2}$，极限值为 $\langle v,Qv\rangle$。另一方面 (4) 右端按 (2) 取极限，正紧 $b$ 段上 $s/b$ 同趋无穷。证 (3)。

若 $v_t$ 在 $\Lambda$ 图上关于 $t$ 二次连续可微，导数按 $-iH/2$ 取，例如[单迹紧质量波](../orbit/deficit.md#正算子比较)，可再用[有序压力的内部型 (2)](../../20261211-ising-c4-08-even-spectrum/charge/flux.md#有序极限)
$$
   \mathcal J(w,w)=2\Re\langle\Lambda H^2 w,\Lambda w\rangle
                           -2\|\Lambda H w\|^2+8\|Mw\|^2 .
$$
于是
$$
 \boxed{\quad
   \frac18\int_0^t(1-s/t)\mathcal J(v_s,v_s)\,ds
       =d(v,v)+\frac{z_v(0)}{2t}-\frac{D_v(t)}2 .
       \quad}                                                      \tag{5}
$$
直接把 $z_v''(s)=2m_v^2-\mathcal J(v_s,v_s)/4$ 积分两次即可。因此左边普通极限在 (3) 第一支为 $d(v,v)+\langle v,Qv\rangle$，其它情形趋正无穷。没有使用 $\mathcal J$ 逐时非负性，也没有将 (5) 的端点线性窗去掉。

公式 (2) 与 (3) 只通过一个波的长度方差恢复伸缩型。[整份位置的运输](motion.md)使用同一份耗散比较随机位置谱点。
