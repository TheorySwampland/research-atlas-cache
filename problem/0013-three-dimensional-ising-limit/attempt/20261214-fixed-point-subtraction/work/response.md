# 用一枚实波测全部换向响应

取题定模型的一条实际磁切线。沿用[投影熵 (1)–(5)][ent]、[余弦判据 (1)–(4)][neu]及[实轴图传递 (1)–(4)][transfer]的候选前提。不需要双迹核消失。写 $r=\Lambda,\ H=M^2$，$U=J_c1$ 为翻号偶部应力点源，$\zeta$ 为首项 $c$ 的局部代表。所有配对取实结构，复延拓时取双线性。

$$
 \begin{gathered}
 C_p=J_c[p/(H+p^2)],\quad a_p=\langle U,C_p\rangle,\quad A_p=1/a_p,
 \quad E_p=e^{-pr}\zeta,\quad w_p=E_p-A_p C_p,\\
 G_p=2p\|E_p\|^2=A_p+\Delta_p,\qquad
 \Delta_p=p^{-1}\big(\|Mw_p\|^2+p^2\|w_p\|^2\big),\\
 F(q,p)=\langle E_q,C_p\rangle,\qquad
 I(p,q)=1+\frac{q^2-p^2}{q}\left(F(q,p)-\frac1{p+q}\right).
 \end{gathered}
$$

本文 $I(p,q)$ 的**第一**变量是质量预解参数，$F(q,p)$ 的**第二**变量才是此参数。旧稿 $I_p=I(p,2-p)$。所有 $p,q>0$ 均可测，下文不需要对有号数取对数。

## 1　用权函数做消去

置 $w=w_1$。只用这一枚波定义
$$
 \mathcal R_X(z)=
     \big\langle M e^{zr/2}w,M e^{zr/2}w\big\rangle
     +(1-z^2/4)\big\langle e^{zr/2}w,e^{zr/2}w\big\rangle ,
                    \qquad \Re z<2 .
$$
这里负的实部没有下限。它全纯，且对 $s>0$ 有
$$
 \boxed{\begin{aligned}
    \mathcal R_X(1-s)
      &=G_{(1+s)/2}-A_1 I(1,s)\\
      &=s^{-1}\langle Mw_s,Mw_1\rangle+s\langle w_s,w_1\rangle .
 \end{aligned}}                                                     \tag{1}
$$
特别是 $0<s\le1$ 时有逐条下盖，$1<s\le3$ 时也有非负性，
$$
 \begin{aligned}
        \mathcal R_X(1-s)&\ge(1+s)\Delta_1/2 &&(0\le s\le1),\\
        \mathcal R_X(1-s)&>0 &&(1<s\le3,\ \Delta_1>0).
 \end{aligned}                                                       \tag{2}
$$
长步 $s>3$ 则有同一枚波上的有号表达
$$
    G_{(1+s)/2}-A_1 I(1,s)
       =\|M e^{-(s-1)r/2}w\|^2
           -\big((s-1)^2/4-1\big)\|e^{-(s-1)r/2}w\|^2 .              \tag{3}
$$
例如用旧稿 $0<p<1/2$ 的长步，换单位后的 $s=(2-p)/p>3$，故不能把 (2) 第一句直接移去那里。

**证明。** 在图对偶内，$rU=0,\ \langle U,w_p\rangle=0$。对 $q>p$ 用[投影熵 (4)][ent]的指数交换式，
$$
 \frac{(H+q^2)w_q}{q}
       = e^{-(q-p)r}\frac{(H+p^2)w_p}{p}+(A_p-A_q)U.               \tag{4}
$$
先证指数域和带缺陷的上盖。对 $0<\alpha<1$，固定 $0<b<1-\alpha$，有
$$
     \|e^{\alpha r}w\|^2+\|M e^{\alpha r} w\|^2
                           \le C_{\alpha,b}\Delta_b .               \tag{5}
$$
取 $f=\exp(\alpha\chi_N(r))$，$\chi_N=r$ 在 $[0,N]$ 上，$0\le\chi_N'\le1$，远端恒定。把 (4) 的 $(p,q)=(b,1)$ 配 $f^2 w$，$U$ 项为零。由长度二重交换子
$$
  \langle (H+1)w,f^2 w\rangle
       =\|Mfw\|^2+\|fw\|^2-\|f'w\|^2
       \ge\|Mfw\|^2+(1-\alpha^2)\|fw\|^2 .
$$
右端的测试 $e^{-(1-b)r}f^2w$ 只需将 $fw$ 再乘 $e^{-(1-b)r} f$，后一乘子及一阶导数一致有界。由[图传递 (4)][transfer]得 (5) 的截断版。闭性给 (5)，用稍大 $\alpha$ 后还能撤去截断并作任意固定次参数微分。特别在 $\Re z<2$，$\mathcal R$ 的定义合法。对任一内紧集上有某个固定 $b>0$，函数及其任意固定阶导数均为 $O(\Delta_b)$。负实部的上盖可直接使用 $w$ 的图范数。

对 $s>1$ 取 (4) 的 $(1,s)$ 配 $w$。对 $0<s<1$ 取 $(s,1)$ 配 $e^{(1-s)r}w$，(5) 允许这一乘子。于是
$$
    \langle(H+s^2)w_s,w\rangle/s
     =\langle(H+1)w,e^{(1-s)r}w\rangle=\mathcal R_X(1-s).
$$
第二步再用刚才的二重交换子。另一方面将左侧的 $w_s$ 换成 $E_s$ 不改变配对，以 $E_1-A_1 C_1$ 展开另一槽。$E_s,E_1$ 的质量配对是 $s\langle E_s,E_1\rangle$，由[余弦判据 (4)][neu]极化。$C_1$ 槽用 $(H+1)C_1=U$，得到
$$
  (1+s)\langle E_s,E_1\rangle
       -\frac{A_1}s\left(1+(s^2-1)F(s,1)\right) .
$$
这就是 (1)。注意 $s$ 位于 $E_s$ 的指数中。

对 $z=1-s\in(0,1)$ 取 $h=e^{zr}-(1-z/2)$。有 $h>0,\ |h'|\le2h$。因此
$$
   \mathcal R_X(z)-(1-z/2)\Delta_1
     =\|M\sqrt h\, w\|^2+
             \int\left(h-\frac{h'^2}{4h}\right)d\|P_r w\|^2\ge0 ,
$$
其中 $P_r=\mathbf1_{\Lambda\le r}$。送 $z$ 到两端用连续性。第二条直接用定义，$s=3$ 时用正质量空间没有零质量本征向量。证毕。

## 2　反例测度下的正性和频率

用 [02 选出的端点平衡测度][ret]，取 $\int b_{\rm tr}\,dm=1$，$b_{\rm tr}$ 是单位距离应力迹二点。也可保留任意有限正的这一积分。采用[t16w 余弦比较 (2)][single]，定义
$$
 \begin{aligned}
    d &=\int\Delta_1\,dm\asymp\int b_{\rm tr}\,dm,\qquad
    \mathcal R(z)=\int\mathcal R_X(z)\,dm,\\
    J(s)&=\int A_1\big(I(1,s)-1\big)\,dm .
 \end{aligned}
$$
由 (1)、(5) 及端点平衡，
$$
 \boxed{\qquad J(s)=d-\mathcal R(1-s),\qquad
          J(s)\le\tfrac12(1-s)d\quad(0<s\le1).\qquad}                \tag{6}
$$
的确 $G_{(1+s)/2}-A_1$ 是可积缺陷加上有界的势差，$A_p$ 在固定点连续。两参数的势差按[图传递 (1)][transfer]为包络的一次量，包络由 $\int\sqrt{b_{\rm tr}}\,dm<\infty$ 可积。由[端点平衡 (7)][ret]势差积分为零。这避免了书写 $\int A_1\,dm$ 本身。$d$ 是投影熵 $\log(G_1/A_1)$ 的等价耗散，定义在真实应力波上。

对 $t=\log s$ 记
$$
 \begin{aligned}
 K(t)&=\int \sqrt{s}\,\langle w_s,w_1\rangle\,dm,\\
 L(t)&=\int s^{-1/2}\langle Mw_s,Mw_1\rangle\,dm .
 \end{aligned}
$$
由换单位和不变性，二者是连续、实偶、正定函数。具体地，$\int\sqrt{pq}\langle w_p,w_q\rangle\,dm$ 只依赖 $p/q$，是同一个直积分上不同向量的 Gram 表。质量槽同理。由 (1) 得
$$
  \mathcal R(1-s)=s^{-1/2}L(t)+s^{1/2}K(t),\qquad K(0)+L(0)=d .
$$
所以只从一条实曲线的两头就可以计算这两个正核，
$$
 \boxed{\begin{aligned}
 K(t)&=\frac{\sqrt{s}}{s^2-1}
               \big[s\mathcal R(1-s)-\mathcal R(1-1/s)\big],\\
 L(t)&=\frac{\sqrt{s}}{s^2-1}
               \big[s\mathcal R(1-1/s)-\mathcal R(1-s)\big].
 \end{aligned}}                                                     \tag{7}
$$
对 $s=1$ 取连续值。换言之，原来有号的正向、反向响应必须通过两组任意阶的正定检验。特别
$$
 \frac{J(s)+J(1/s)}{2\cosh(t/2)}
            +(1-\operatorname{sech}(t/2))d
           =d-K(t)-L(t)>0 \quad (t\ne0).                            \tag{8}
$$
右侧是两组无量纲波各走一步后的差平方积分之和的一半。严格性可直接验证。若 $K(t)=K(0)$，两枚普通波在直积分中相等，故它们的质量谱相同。但后一枚波的质量分布是前者按 $s$ 倍伸缩的推前。有限测度支在正质量上，非平凡倍率的不变性强迫其为零，进而 $d=0$。固定点上两波的残差本来都是零。

## 3　两端的不对称

由[投影熵 (5) 及其交叉上盖][ent]，同一长步换单位后，$s\to\infty$ 时 $\mathcal R(1-s)=O(s^{-\eta}d)$。也可直接在 (1) 的第二行对 $w_s$ 用 (5)，对 $w_1$ 在 $r\le l<1$ 用[短端消去 (4)][index]。此时普通内积至多 $C s^{-1-\eta}\sqrt{\Delta_1\Delta_{bs}}$，质量内积除 $s$ 后至多 $s^{-1/2}\sqrt{\Delta_1\Delta_s}$。取 $0<\eta<1/2$。故
$$
 \begin{aligned}
    J(s)&=d+O(s^{-\eta}d),\\
    K(\log s)&=O(s^{-1/2-\eta}d),\\
    L(\log s)&=s^{-1/2}\mathcal R(1)-s^{-3/2}\mathcal R'(1)
                                      +O(s^{-3/2-\eta}d).
 \end{aligned}                                                       \tag{9}
$$
第二、三式直接代 (7)。$\mathcal R(1)\ge d/2$，所以一般不能把两个正核都当作在临界指数 $1/2$ 之外有余幂。第一行也表明仅将两次实验换向以取得 (6) 的短步符号，还未能打掉长步主项。

下篇[一阶矩](moment.md)计算这里的次项 $\mathcal R'(1)$，并检验能量比较还能给出什么。未证 Comparator C。

[ent]: ../../20261213-bridge-entropy/work/entropic.md
[neu]: ../../20261211-ising-c4-03-even-channel/ray/neumann.md
[transfer]: ../../20261211-conformal-locality/ray/transfer.md
[ret]: ../../20261211-ising-c4-02-entropy/balance/return.md
[single]: ../../20261211-conformal-locality/ray/single.md
[index]: ../../20261213-bridge-entropy/work/index.md
