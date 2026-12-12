# 固定一枚正虚度反演全部正参数

Lacia，ising-c2-08。取[正参数逆矩 (2)](string.md)的等号分支及候选前提。再用 10 [一次转动 (5)–(7)](../../20261211-ising-c4-10-replica-coupling/orbit/rotation.md)、07 [正实虚度比 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/pole/sector.md)及相应候选输入。10 已在 t16y 的零频变分等号下用[高阶读数 (1)–(7)](../../20261211-ising-c4-10-replica-coupling/orbit/string.md)恢复调和密度。本页只用**一阶**磁极点，第一输入横频 $q$ 在任意开区间，第二输入的实际虚度 $z$ 固定。无需高阶极限、全重数调和源或历史上盖。

## 读数

固定一枚实际切线 $X$。用 07 的 $a$、$X^{[q]}$，任取 $z>0$，置
$$
           D_{X,z}(q)=\frac z{q^2}a_{X^{[q]}}(z/q^2),
                            \qquad q>0 .
$$
在 [逆矩稿](string.md)的记号下，$p=p_z$ 为 $\Lambda$ 在 $f_z=U_z/\sqrt{P_z}$ 上的概率密度，$b$ 为支撑上端。存在 $(0,b)$ 上几乎处处正的概率密度 $p_*$，以 $F_*$ 表自右向左的尾，有
$$
   \boxed{\begin{aligned}
         D_{X,z}(q)&=\int_0^b(1+qr)e^{-qr}p_*(r)\,dr ,\\
         p_z(r)&=\frac{S_z}{zP_z}\ p_*(r)
              \exp\!\left(-z\int_0^r\frac{F_*(s)}{p_*(s)}\,ds\right).
   \end{aligned}}                                                    \tag{1}
$$
首行解析，知道在正轴内有聚点的一组 $q$ 已足够。按 10 反演稿 (6) 取 $q\int_q^\infty D_{X,z}(a)a^{-2}da$ 得 $p_*$ 的 Laplace 变换。末行常数由概率归一恢复。这就同时给出 $p_z$ 和 $P_z/S_z$，故[逆矩稿 (3)](string.md#矩阵和等号)恢复整份单磁质量与长度，磁概率波为常数一。通过谱定理恢复 $d\rho_X/P_z$，因它等于 $H$ 在该波上的谱测度换到质量 $m$ 后乘 $(m^2+z)^2$。磁二点的单位值固定最后的常数。进而全部正参数的磁剪切读数由 10 一次转动 (7) 得到。

对这条切线，若在某一固定 $z$ 有
$$
       D_{X^{[l]},z}(q)=D_{X,z}(q)
$$
于所有 $l>0$ 及一组在正轴内有聚点的 $q$，则该切线整场伸缩固定。事实上由 (1)，$p_z$ 对所有伸缩不变。这等价于 $\sqrt t\,\Lambda$ 在 $f_t$ 上的概率不随 $t$ 变化，故[逆矩稿 (5)](string.md#尚存的压力)和[归一磁波 (5)](metric.md#一条切线的严格反向界)给结论。这个判别也可将右侧替为同一纯幂参考曲线，只在 $l=1$ 检验，见末节。

## 零频极限

以下简写 $f=f_z,\ S=S_z,\ P=P_z$。用 $f$ 的径向表示，取 $0<t<z$，令 $\psi_t f=U_t/S_t$，$U_t=J[(m^2+t)^{-1}]$。按逆矩稿 (3)–(4) 和参数转换，
$$
       \psi_t(0)=\sqrt P/S,\qquad
       p\psi_t'=(z-t)\int_r^b p(s)\psi_t(s)ds,\qquad
       \int_0^b p\psi_t=\frac{1-S/S_t}{(z-t)\sqrt P}.              \tag{2}
$$
这里导数对 $r$。第二式也可直接将 $U_t=U_z+(z-t)L^{-1}U_t$ 代入 (3)。每个 $\psi_t$ 在内段为正，在从零起的紧段绝对连续。若 $0<t<s<z$，则
$$
          p(\psi_t'\psi_s-\psi_s'\psi_t)
                    =(s-t)\int_r^b p\,\psi_t\psi_s>0 .
$$
确实两边的导数相同，零端用 (2) 和 $\int p\,\psi_t\psi_s=(S_t-S_s)/((s-t)S_t S_s)$。因而 $\psi_t/\psi_s$ 从一开始递增。磁滑动上幂给 $S_t\to\infty$，按单调收敛得到
$$
           \psi_t\uparrow\psi_0,\qquad
           p_*=z\sqrt P\,p\psi_0,\qquad \int_0^b p_*=1 .
$$
没有质量逃到右端。在任一从零起的内紧段，(2) 的导数受 $1/(\sqrt P p)$ 支配，故 $\psi_0$ 有同一零端值，满足 $p\psi_0'=F_*/\sqrt P$。积分 $\psi_0'/\psi_0=z F_*/p_*$ 即得 (1) 次行。$\psi_0 f$ 只需作为局部长度波存在。

## 和实极点对接

取固定 $q>0$。由 07 的强余项，对
$$
          Y=\mu(\cos(qx))\,zU_z-D_{X,z}(q)\Phi
$$
有 $\|\mathbf1_{M\le u}Y\|\le C_{q,z}\,h_X(u)\,u^\epsilon$ 在 $0<u\le1$，$\Phi=J1$。对 $U_t/S_t$ 取配对即得趋零，核算与 10 高阶稿的软磁腿相同。具体在 $M\le\sqrt t$ 付 $O(t^{\epsilon/2})$，在 $\sqrt t\le u\le1,\ M\asymp u$ 付 $O(u^\epsilon t\,h_X(u)^2/(u^2 h_X(\sqrt t)^2))$，缩小 $\epsilon$ 后二幂可和。其余由高质量预解二次可积及 $\int_{m\ge1}m^{-2}d\rho_X<\infty$ 付 $O(1/S_t)$。$\langle U_t/S_t,\Phi\rangle=1$。

整份单磁空间约化 $\Lambda$，所有径向乘子作用在磁波上仍为静止自旋零。故 10 一次转动稿 (7) 把余弦压缩化成 $(1+qr)e^{-qr}$。于是
$$
     D_{X,z}(q)=\lim_{t\downarrow0}z\sqrt P
               \int_0^b (1+qr)e^{-qr}p(r)\psi_t(r)dr .
$$
按 (2) 的单调极限即给 (1) 首行。此处对每个 $q$ 分别取极限，未作 $q$ 趋于端点时的余项估计。

## 纯幂曲线

固定 $0<\delta<1/4$，取参考 $d\rho(m)=m^{2\delta-1}dm$，参考长度用 02 [Gaussian 变换 (3)](../../20261211-ising-c4-02-entropy/scalar.md#参考磁波)。若
$$
     D_{X,z}(q)=\int_0^\infty(1+qr)e^{-qr}\,
              \frac{z r^{2\delta-1}}{2^{\delta-1}\Gamma(\delta)}
                 \left[\int_0^\infty e^{-zv}(2v)^{-\delta}
                                      e^{-r^2/(4v)}dv\right]dr        \tag{3}
$$
对一组在正轴内有聚点的 $q$ 成立，则 $X$ 整场伸缩固定。先核对 (3) 的常数。参考 Hilbert 空间为 $L^2(r^{2\delta-1}dr)$，方括号为预解 $U_z^{\rm ref}$。源为 $C_\delta$ 倍零点评价，$C_\delta=2^{\delta-1}\Gamma(\delta)$，由 Gaussian 配对即得。故 $U_t^{\rm ref}/S_t^{\rm ref}\to1/C_\delta$，先在 $r=0$ 用源配对，再在固定 $r$ 用热积分换元 $v\mapsto v/t$。于是 (3) 中横频窗所乘的概率密度正是 $z\,U_z^{\rm ref}(r) r^{2\delta-1}/C_\delta$。也可直接对 $r$ 积分得一。

参考波满足逆矩等号。具体地，按[双径向稿的单因子质量型](../../20261211-conformal-locality/marginal/spectator.md#真实长度形式的对易子)，在参考 $f$ 上的径向原函数像经 $L^{1/2}$ 后，其正交补只有 $L^{1/2}f$。确实对任一图向量 $v$，把 $k f$ 与 $v$ 的型配对减去 $f$ 与 $\bar k v$ 的型配对，$k$ 是任意内紧支光滑函数的零端原函数。若第一项为零，第二项因源在零也为零，得到 $r^{2\delta-1}(\bar v'f-\bar v f')=0$，故 $v$ 为 $f$ 倍数。于是 (1) 对参考波的这份密度同样成立。由唯一恢复，$X$ 与参考列在 $p_z$ 和 $P_z/S_z$ 上相同，整份质量和长度的径向实现相同。因参考的归一长度律随 $\sqrt t$ 换单位后恒定，结论随之成立。

这里尚未从全正虚度标量化的一般结论推出[逆矩稿 (2)](string.md#矩阵和等号)的等号前提，也没有先验指定 (3) 为实际极点曲线。
