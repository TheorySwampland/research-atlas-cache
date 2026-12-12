# 标记空间的带权传递与球面位置谱隙

沿用[正有界权 (1)–(4)](elliptic.md)、[标量谱隙 (1)–(2)](trap.md)及其全部候选前提。取同一固定正磁参考 $F_*$，写 $M=M^{F_*}$，$\mu=\pi(d\xi)M(dy)$，$\mathcal E=L^2(\mu)$，$\mathcal B=L^2(\pi(d\xi)M(dy)M(dz))$。$\delta=D^*$ 是真面物理梯度的伴随，$d$ 是 [07 联合闭型 (2)][form]的反对称微分，
$$
      (d v)_{yz}=D_z v_y-D_y v_z+c_{F_*}(y,z)(v_y-v_z).
$$
初始测试 $\mathscr C$ 取同稿的有限和 $f(y)a(\xi)$，$f$ 光滑紧支，$a$ 是有限个有界正高度预测的光滑函数。记 $\mathcal R=\overline{\operatorname{Ran}D}$ 为不带权的梯度闭像。

## 结论

对
$$
      q(y)=\tfrac12\big(r+|y-x|^2/r\big),\qquad r>0,
$$
在完整单标记空间上有
$$
 \boxed{\qquad
       \|\delta(qv)\|^2+\tfrac12\|\sqrt{q(y)q(z)}\, d v\|_{\mathcal B}^2
                     \ \ge\ \tfrac12\|\sqrt q\,v\|_{\mathcal E}^2
                         \qquad(v\in\mathscr C).
       \qquad}                                                     \tag{1}
$$
还可消掉散度代价，得到
$$
 \boxed{\qquad
      \inf_{b\in\mathcal R}\|\sqrt q\,(v-b)\|_{\mathcal E}^2
                      \le\|\sqrt{q(y)q(z)}\,d v\|_{\mathcal B}^2 .
       \qquad}                                                     \tag{2}
$$
这里无穷范数允许取 $+\infty$。除初始测试外，(2) 对下文明确的有界测试也成立。两式都不假设在全部标记空间上的平移谱锥。关键是正传递的常向量恰是一个实际梯度。

## 先处理有界正权

令 $p$ 为实常数加实光滑紧支函数，有一致正下盖。写 $\mathcal E_p=L^2(p\,d\mu)$，在 $\mathscr C$ 上置
$$
          \mathfrak h_p(v)=\|\delta(pv)\|^2+
                               \tfrac12\|\sqrt{p(y)p(z)}\,d v\|^2 .
                                                                    \tag{3}
$$
这是稠密可闭的非负型。确实第一项用 $\delta$ 闭性，第二项的 $d$ 本身可闭于 $\mathcal E\to\mathcal B$。为看后者，假设 $v_n\to0,\ dv_n\to W$。分别在两位置放支撑紧且严格分开的光滑窗，再乘预测的有界光滑函数作测试。$D_z(v_n)_y$ 由[联合闭型 (3)–(4)][form]的分部积分移到测试上，所得配对受固定常数乘 $\|v_n\|_{\mathcal E}$ 上盖。另一端换位同理。$c_{F_*}$ 在这种分离处有界，乘以位置质量的代价由局部质量高矩支付。故 $W$ 在所有这类测试上为零，按该稿的稠密性和 $M$ 无原子即为零。$p$ 的正上下盖允许在此用等价范数。下文仍记 (3) 的型闭包为 $\mathfrak h_p$，对应算子为 $K_p$。

有界向量 $v$ 若在无权联合型域 $\mathscr V$，便在 (3) 的闭包中。事实上按[正有界权稿](elliptic.md)用于预测梯度的同一论证，取共同有界的 $\mathscr C$ 型逼近，得到 $p v_n\to p v$ 于 $\mathscr V$，同时 $d v_n\to d v$ 于 $\mathcal B$。乘 $p$ 新增的跳差只用[全平面尾 (1)][tail]及对角的一阶权差。由无权分解 $\|\delta w\|^2\le\mathfrak h(w)$ 得断言。

## 取绝对值

对实 $v\in\mathscr C$，有 $\mathfrak h_p(|v|)\le\mathfrak h_p(v)$。先在无权型中把
$$
             A_{yz}(v)=D_z v_y+c_{F_*}(y,z)v_y
$$
作为对角外的简写。用无权分解的第一式，
$$
 \mathfrak h_p(v)=\mathfrak h(pv)
              +\tfrac12\iint\!
                  \big[p_y p_z|d v|^2-|d(pv)|^2\big]\,
                                \pi(d\xi)M(dy)M(dz).
$$
积分记号合并了同一面及两个位置。括号内按 $d v=A_{yz}(v)-A_{zy}(v)$ 逐点展开，交叉项相消，只剩
$$
       p_y(p_z-p_y)|A_{yz}(v)|^2+p_z(p_y-p_z)|A_{zy}(v)|^2 .
$$
此式只在**比较绝对值前后**使用，不将两个未必绝对可积的单项分别积分。对 $|v|$，记录微分换成 $\operatorname{sgn}(v_y)D_z v_y$，零处取零，可用 $\sqrt{v^2+\epsilon^2}-\epsilon$ 的链式法则及跳差支配收敛得到。该逼近在 $\mathscr V$ 内，可按[联合闭型稿][form]对确定位置和有限预测变量作光滑分离逼近；上节允许用于 $\mathfrak h_p$。因此在 $v_y\ne0$ 时 $|A_{yz}|^2$ 不变，$v_y=0$ 时它由 $|D_z v_y|^2$ 变为零。与 $\mathfrak h(pv)$ 中记录梯度项的变化合并，净变化为
$$
                -\iint_{\{v_y=0\}}p_y p_z |D_z v_y|^2\,
                                  \pi(d\xi)M(dy)M(dz)\le0 .
$$
余下跳能在取绝对值后不增，势项不变。这就证明型不等式。以闭型下半连续扩到整个型域。对非负输入的预解变分式取绝对值，再以预解式的幂逼近热半群，故 $e^{-sK_p}$ 保持非负。

## 交织

视 $D$ 为 $\mathcal H$ 到 $\mathcal E_p$ 的闭算子 $D_p$，定义域仍为 $\operatorname{Dom}H^{1/2}$。则 $D_p^*D_p=T_p$，$D_p^*v=\delta(pv)$。对每个 $u\in\operatorname{Dom}T_p$，
$$
      D_p u\in\operatorname{Dom}K_p^{1/2},\qquad
         d D_p u=0,\qquad \mathfrak h_p(D_p u)=\|T_p u\|^2 .
$$
在预测核上由 [05 入域 (1)][domain]和有界向量段成立，推广到整个算子域正用到[正有界权 (1)](elliptic.md)的共同算子核。若 $u\in\operatorname{Dom}T_p^{3/2}$，与任意型域 $v$ 配对得
$$
        \mathfrak h_p(D_pu,v)=\langle T_pu,D_p^*v\rangle
                            =\langle D_pT_pu,v\rangle_{\mathcal E_p}.
$$
因此
$$
 \boxed{\quad
      e^{-sK_p}D_p u=D_p e^{-sT_p}u,\qquad
        u\in\operatorname{Dom} H^{1/2},\ s>0 .
      \quad}                                                        \tag{4}
$$
在 $D_p e^{-sT_p}u$ 上解热方程即可。于是同一集合 $\mathcal R$ 在 $\mathcal E_p$ 中约化 $K_p$，记带权正交投影为 $P_p$。按 $D_p T_p^{-1/2}$ 的等距识别，投影到 $\mathcal R$ 的型域向量都来自某个 $D_pu$，$u\in\operatorname{Dom} T_p$ 的型范数极限，先对 $T_p$ 作离零及离无穷的谱截断即可。因此
$$
          \mathfrak h_p((1-P_p)v)=
                           \tfrac12\|\sqrt{p(y)p(z)}\,d v\|^2 .       \tag{5}
$$

## 二次权与完整空间

取有界正权 $p_n\uparrow q$，在半径 $n$ 球内等于 $q$，球外平滑截向常数，可取升高的凹截断作用于 $|y-x|^2$。下文允许 $v$ 为任意有界向量，满足
$$
    \sqrt q\,v\in\mathcal E,\quad v\in\operatorname{Dom}K_{p_n}^{1/2}
                       \quad(\forall n),\quad
                  \sqrt{q(y)q(z)}\,d v\in\mathcal B .
$$
$\mathscr C$ 满足这些要求。具体地，$D_z v_y$ 在 $y$ 紧片以外为零且有界，配 $q(z)$ 只需 $E[M(\text{紧片})\int q(z)M(dz)]<\infty$，由[全平面尾末节][tail]的单位片 $L^2$ 质量上盖 $O((1+|z|)^{-4p_*})$ 及 $p_*>1$。$c_{F_*}$ 所乘的差项用同稿 (1)，对角靠光滑差，远处只多另一位置的二次权。

非负性和 (4) 给出
$$
 \begin{aligned}
  \langle v,e^{-sK_{p_n}}v\rangle_{\mathcal E_{p_n}}
     &\le \|v\|_\infty^2
                   \langle 1,e^{-sK_{p_n}}1\rangle_{\mathcal E_{p_n}}\\
     &=\|v\|_\infty^2
               \langle u_{F_*},T_{p_n} e^{-sT_{p_n}}u_{F_*}\rangle .
 \end{aligned}                                                       \tag{6}
$$
关键是 $1=D_p u_{F_*}$。$T_{p_n}$ 的递增型极限在
$$
       \mathcal V_{\max}=\{u\in\operatorname{Dom}H^{1/2}:
                                           \sqrt q\,D u\in\mathcal E\}
$$
上取 $\|\sqrt q Du\|^2$。记其算子为 $T^{\max}_q$。不要求该域等于[谱隙稿](trap.md)所取预测核的型闭包。[平方余项 (1)](trap.md)的 Fourier 证明直接适用于 $\mathcal V_{\max}$，故仍有去真空的谱隙 $1/2$。这里两种梯度实现计算所有位置权下的平方相同，可先在预测上核对有界截断，再按无权型收敛及单调极限。

为说明收敛，可对 $\langle u,(1+T_{p_n})u\rangle-2\Re\langle w,u\rangle$ 的极小元取弱极限。每个固定较小权的闭型给下半连续，其上确界恰为极限型。代入极限极小元作反向上盖，得极小值收敛，严格二次项再给强收敛。因此预解式强收敛，$s>0$ 固定时用 $(1+\lambda)^{-1}$ 的多项式一致逼近 $\lambda e^{-s\lambda}$。由 (6) 得
$$
    \limsup_{n\to\infty}
             \langle v,e^{-sK_{p_n}}v\rangle_{\mathcal E_{p_n}}
          \le C_{v,F_*} e^{-s/2}\qquad(s\ge2).
$$

先取 $v\in\mathscr C$。$n$ 大时 $p_n v=qv$，(3) 的值由单调收敛趋于 (1) 左端。另一方面谱 Jensen 给热配对的下盖
$$
       \|v\|_{\mathcal E_{p_n}}^2
         \exp\big(-s\,\mathfrak h_{p_n}(v)/\|v\|_{\mathcal E_{p_n}}^2\big).
$$
先送 $n\to\infty$，再送 $s\to\infty$，得 (1)。

对一般的上述有界 $v$，令 $v_n^\perp=(1-P_{p_n})v$。因为投影约化，$v_n^\perp$ 的热配对不超过 $v$ 的热配对，仍可用同一上盖，不须投影后有界。按 (5) 其型值收敛至 $\tfrac12\|\sqrt{q(y)q(z)}\,d v\|^2$。投影后的范数平方为
$$
           \inf_{b\in\mathcal R}\|\sqrt{p_n}(v-b)\|^2 ,
$$
随 $n$ 增加到 (2) 左边。确实极小元在不带权空间有界，任一弱极限仍在闭子空间内，再对每个固定小权用弱下半连续即可。对投影后向量作刚才的 Jensen 比较得 (2)。

(1)–(2) 的右侧谱常数来自标量真空之外的能带，未在标记空间假定任何额外谱条件。下一页给[两个位置的消去](chord.md)。

[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/shell/tail.md
[domain]: ../../20261211-ising-c4-05/evolution/domain.md
