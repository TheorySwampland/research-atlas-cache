# 从逐个虚度到复参数带与增长阶数

**条件定理。** 本页恢复研究时采用 07 [全输出纪录 (1)–(8)](../../20261211-ising-c4-07-radial-comparison/pole/record.md)、02 [全倍率系数 (1)–(3)](../../20261211-ising-c4-02-entropy/front/coefficient.md)、t16w [磁质量 (1)](../../20261211-conformal-locality/light/scalar.md)与所列候选前提。另明确假设下述 (H)，为 06 [不等虚度 (1)–(3)](../../20261211-c4-06-exterior-response/jetcheck/chart.md)、11 [接合 (1)–(2)](../../20261212-ising-11-scale-rigidity/glue.md)、本端[对数半径 (2)–(3)](../modular/radius.md)等对固定 $d>1$ 的工作所指向的接口。未在此重审从这些稿件到 (H) 的整条证明。t16w [全阶极点 (1)–(2)](../../20261211-conformal-locality/light/power.md)已有磁词配对的复圆盘。以下对象为**全部内部质量输出的范数**。所需的实参数估计容许常数逐点变化。

## 假设与结论

$X$ 取任一实际归一磁切线。$m,M$ 分别是输入磁质量与输出内部质量，$J$ 是单磁嵌入，$\Phi=J1$ 在有限质量带使用，$\mu$ 为同一增广网的内部位置概率。令
$$
  \delta_+=\beta-1/2\in(0,1/4),\quad n_X(t)=K_X(1/t)/t,\qquad
  A=\mu(\cos x)\ \text{或}\ \mu(\sin x),
  \qquad G_X(z)= A J[(m^2+1-z)^{-1}].
$$
此处 $A$ 是有界位置乘子，和真面生成元区别。取一枚共同充分大的 $L_0$，使
$P_t=\mathbf1_{M\le L_0 t}$ 满足 $\|P_t\Phi\|\asymp\sqrt{n_X(t)}$，$t>0$。记 $B_t$ 为 $P_t$ 减去到 $P_t\Phi$ 的复正交投影。要求某个共同 $\eta>0$ 使在每个固定 $d>1$，
$$
  \boxed{\quad
    \| B_t G_X(1-d)\|\le C_d\sqrt{n_X(t)}\, t^\eta ,
                             \qquad 0<t\le1 .
  \quad}                                                           \tag{H}
$$
这里只要求几乎每个 $d>1$ 有效，且不约束 $C_d$。按 07 长度换元，等价地可用 $q=1/t$ 与 $M\le L_0$，在切线 $X^{[t]}=X(\cdot/t)/g_X(1/t)$ 上测试
$\mu(\cos(qx))J[(m^2/q^2+d)^{-1}]$ 或正弦的最优磁误差。此处保留 $1/d$ 以便作 Taylor 展开。在 (H) 上不同实值或复值的投影约定均可给所需上盖。

写
$$
  u(z)=\frac2\pi\Re\arcsin\sqrt z
       \quad (z\notin[1,\infty)),\qquad
   \Omega_\eta=\{u(z)<\eta/(\eta+\delta_+)\}.
$$
两割线之间取 $0<\Re\arcsin\sqrt z<\pi/2$，在 $(-\infty,0]$ 上以零连续延拓 $u$。有全纯函数 $b_X$ 于 $\Omega_\eta$，对实 $z$ 取实值，正弦时恒零。任取紧集 $K\Subset\Omega_\eta$，$0<\epsilon<\eta-(\eta+\delta_+)\max_K u$，有
$$
 \boxed{\quad
    |b_X(z)|+
       \frac{\|P_t(G_X(z)-b_X(z)\Phi)\|}
            {\sqrt{n_X(t)}\, t^\epsilon}
                      \le C_{K,\epsilon}\quad (z\in K,\ 0<t\le1).
 \quad}                                                            \tag{1}
$$
因此虚度比 $d=1-z$ 的实区间可扩至
$$
                   d>\cos^2\frac{\pi\eta}{2(\eta+\delta_+)} .
$$
令 $0<r<\sin^2(\pi\eta/[2(\eta+\delta_+)])$，$\epsilon$ 对闭圆盘 $|z|\le r$ 如上选择。记 $c_{j,X}$ 为 $b_X$ 的 $j-1$ 次 Taylor 系数，$j=1,2,\ldots$。则
$$
 \boxed{\quad
 |c_{j,X}|+
   \frac{\|P_t(AJ[(1+m^2)^{-j}]-c_{j,X}\Phi)\|}
            {\sqrt{n_X(t)}\, t^\epsilon}
                    \le C_{r,\epsilon} r^{1-j} .
 \quad}                                                            \tag{2}
$$
例如 $j\le 1+\epsilon\log(1/t)/(2\log(1/r))$ 时，除去 $\sqrt{n_X(t)}$ 后误差仍为 $O(t^{\epsilon/2})$，无需再固定 $j$。由唯一性 $c_{j,X}$ 正是 02 的全倍率系数在 $q=1$ 处的值。若在一枚 $X$ 的余弦支上全部 $c_{j,X}=1$，则 $b_X(z)=1/(1-z)$ 在整个 $\Omega_\eta$ 成立。特别是对每个 $d>1$，恢复分子 $d$ 的预解波在低质量的首项都为原磁波。这里未将该结论延伸到所有 $d>0$。

## 取对数后在条带插值

在整个割平面 $z\notin[1,\infty)$，$G_X(z)$ 是内部 Hilbert 空间值全纯函数，局部一致有界。令
$$
           z(w)=\sin^2(\pi w/2),\qquad
           0\le\Re w\le a<1 .
$$
于是 $1-z(w)=\cos^2(\pi w/2)$ 的模至少为 $\cos^2(\pi a/2)$，辐角绝对值至多 $\pi a$，故
$\|G_X(z(w))\|\le C_a$。确实分母模至少 $c_a(1+m^2)$，用磁质量累计上盖。$w$ 的左边线映到 $d\ge1$，$w$ 在开带 $0<\Re w<1$ 时的像是去掉两条割线的平面，$\Re w=u(z(w))$。

考虑任意切线列 $X_i$ 与 $t_i\downarrow0$。设 $N_i=\log(1/t_i)$，令
$$
   F_i(z)=\frac1{N_i}
       \log\frac{\|B_{t_i}G_{X_i}(z)\|}{\sqrt{n_{X_i}(t_i)}} .
$$
零值的对数取负无穷。此函数次调和，且在上述闭带内至多 $\delta_++O_a(1/N_i)$，因为 $\sqrt{n_X(t)}\gtrsim t^{\delta_+}$。在左边线几乎处处有 $\limsup_i F_i(z(w))\le-\eta$。固定开带内一点，对 $F_i(z(w))$ 使用两条边的调和测度上盖。可先把 $F_i$ 从下截在 $-\eta-1$，在有限矩形作比较，竖向高度趋于无穷时两端的调和测度趋零。两直边分别有总质量 $1-\Re w/a,\Re w/a$，且有密度。由共同上盖与反向 Fatou，
$$
  \limsup_i F_i(z(w))
          \le -\eta+(\eta+\delta_+)\Re w/a .
$$
送 $a\uparrow1$。这里没有对 $C_d$ 取上确界或假设其对数可积。

该估计还给在任意割平面内紧集 $K$ 上
$$
   \limsup_i\sup_K F_i
            \le -\eta+(\eta+\delta_+)\max_K u .                     \tag{3}
$$
确实取趋近上确界的点并抽列趋于 $z_*$。在这些点上用同一枚小半径的圆盘平均，圆盘一致紧含于割平面。先用 $\max(F_i,-\eta-1)$，移动圆盘的误差由局部一致有界和对称差面积控制，再用几乎处处的上极限估计及反向 Fatou。缩小圆盘后由 $u$ 的连续性即得，即便 $z_*$ 在非正实轴。由反证取列，(3) 正给统一于 $X$ 的 (1) 余项界，其中先用各自的最优投影系数。

## 恢复标量与同时取阶数

内积右线性。令
$$
            b_{X,t}(z)=\frac{\langle P_t\Phi,G_X(z)\rangle}
                                      {\|P_t\Phi\|^2}.
$$
它全纯。若 $t/2\le t'\le t$，把两次最优逼近都投到 $P_{t'}$，由 (3)、$\|P_{t'}\Phi\|\asymp\sqrt{n_X(t')}$ 及滑动幂得
$|b_{X,t}-b_{X,t'}|\le C_{K,\epsilon}t^\epsilon$。从一逐倍求和，得到局部一致的全纯极限 $b_X$ 及 (1)。实结构给实参数的实系数，横反射使正弦系数为零。对 $|z|\le r<1$，由 $\arcsin$ 零点幂级数的非负系数得 $u(z)\le(2/\pi)\arcsin\sqrt r$。故在此圆盘使用 Cauchy 公式给出 (2)，因为 $G_X$ 的 Taylor 系数在普通内部范数下由有理函数的几何级数得到。最后 $\Omega_\eta$ 连通，而全部单位系数的生成函数是 $1/(1-z)$，得所述确定性。

## 只给两虚度之差

对 $i=0$ 或 $1$ 固定，令 $G_X^{(i)}(z)=(1-z)^i G_X(z)$。$i=0$ 是参数测度 $\delta_d-\delta_e$，$i=1$ 是两枚在零质量归一的磁波之差。下列较弱的输入也足够得到 (1)–(2)。

* 对几乎每对 $d,e>1$，有
  $$
       \|B_t(G_X^{(i)}(1-d)-G_X^{(i)}(1-e))\|
                      \le C_{d,e}\sqrt{n_X(t)}\, t^\eta .            \tag{4}
  $$
* 在 $d=1$，即 $z=0$，有 (H) 的上盖，可取不同的余幂 $\eta_0>0$。这由 07 [纪录 (1)](../../20261211-ising-c4-07-radial-comparison/pole/record.md)取第一个极点及长度换元给出。

确实选一枚 $e$ 使 (4) 对几乎每个 $d$ 成立，改在
$$
       \widetilde G_X(z)=G_X(z)-(1-z)^{-i} G_X^{(i)}(1-e)
$$
上作条带论证。每份闭带 $0\le\Re w\le a<1$ 上额外系数一致有界，故 (3) 直接成立。取 $z=0$，由第二条得到
$\|B_t G_X^{(i)}(1-e)\|\le C_{\eta'}\sqrt{n_X(t)}t^{\eta'}$
对任意 $\eta'<\min(\eta,\eta_0)$。在目标紧集加回这一固定列即可。故仍用原 $\Omega_\eta$，(1) 与 (2) 中另加 $\epsilon<\eta_0$ 即足够。特别没有把 $C_{d,e}$ 在 $e\downarrow1$ 的上盖当成输入。
