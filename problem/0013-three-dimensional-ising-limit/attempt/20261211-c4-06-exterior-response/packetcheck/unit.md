# 放大原子质量的唯一极限

Lacia，ising-06。采用[两频质量律 (1)–(3)](mass.md)和本端[交换路径 (1)–(2)](../packet/exchange.md)的上游候选输入，固定一份伸缩不变概率。下列唯一性只指该概率中的标记极限。证明不比较不同切线的场律。两条任意序列的比较只用反号零点。

## 任意速的交换

令 $p,r$ 实，$m=\min(|p|,|r|)\to\infty$，$v=p+r$。仍用 $W_{p,r}(g)=r^2 G(e^{ipx}g) Z_r$，其中 $g\in C_c^\infty(\mathbb R^\times)$ 允许复值。若 $pr<0$，则
$$
 \boxed{\quad
    \left\|W_{p,r}(g)
       -\left(\frac{v-iM}{v+iM}\right)^j W_{-r,-p}(g)\right\|
                  \le C_g\frac{\log(2+m)}m .
         \quad}                                                     \tag{1}
$$
采用 07 [同号张量输入](../../20261211-ising-c4-07-radial-comparison/chart/same.md)时也可取 $pr>0$。这里保留完整相位。特别地，(1) 中的误差不含较大动量的任何增长。

令 $S(q,t)=t^2\nu(q)Z_t$，取 $g(x)=\int\varphi(h)e^{ihx}dh$。在全轴定义
$$
             I_{p,r}(g)=-\int\varphi(h) S(p+h,r-h)dh .
$$
对每个固定 $p,r$ 普通积分绝对收敛。关键分解为
$$
          S(q,t)=t^2 N_q-\nu(q)D(t),\qquad
             N_q=\nu(q)Z,\quad D(t)=t^2 v_t .
$$
$\|N_q\|\le C\sqrt{|q|}$，$\|\nu(q)\|\le2$，$\|D^{(a)}(t)\|\le C_a|t|^{5/2-a}$ 于 $t\ne0$，最后一式由[有理质量波](../light/energy.md#记号与结论)直接取导数。固定 $q=p+h$，对第二参数从 $r$ 向 $r-h$ 展开至三次。第一项虽可能随 $p$ 增长，却没有 Taylor 余项。第二项在 $|h|\le|r|/2$ 的余项至多 $C |h|^4 |r|^{-3/2}$，在其余部分以 $|r-h|^{5/2}$ 及三次 Taylor 多项式逐项上盖，按 $\varphi$ 的迅降支付。于是无需截去大动量端点即可得
$$
           I_{p,r}(g)
              =\sum_{a=0}^3\frac{(-1)^a}{i^a a!}
                      \partial_r^a W_{p,r}(g^{(a)})
                               +O_g(|r|^{-3/2}).
$$
各系数的 Fourier 积分使用 $g^{(a)}(0)=0$。

对普通范数，任意实 $p$ 都有
$$
   \|\partial_r^a W_{p,r}(h)\|
           \le C_{a,h}\left(\frac{\log(2+|r|)}{|r|}\right)^a
                      \qquad (|r|\ge2)
$$
其中 $h$ 是任一固定离零光滑紧窗。确实在实轴上，先由条件概率将 $|G(e^{ipx}h)|$ 用固定非负光滑大窗的乘子支配，由[图上盖](../packet/band.md#图范数)的普通部分得到常数。在 $|z-r|\le c_0 |r|$ 的小复盘，乘子用 $C_h\Lambda^2$ 支配，$\|\Lambda^2 Z_z\|\le C|r|^{-3/2}$，仅付出 $O_h(\sqrt{|r|})$。按[原交换式的两常数证明](../packet/exchange.md#保留完整相位)即可取导数。这里未对第一参数求导。

将积分投到 $|j|>4$。由 [02 完整式 (2)](../../20261211-ising-c4-02-entropy/balance/vector.md)，接触项处处消失，故
$$
    \mathbf1_{|j|>4} I_{p,r}(g)
        =\mathbf1_{|j|>4}\mathscr R(v) I_{r,p}(g(-\,\cdot\,)).
$$
积分中 $p+h$ 或 $r-h$ 恰为零的两点可略。将两侧各换回 $W$，再用横反射，得到 (1) 在该投影上的结论。由 07 [任意速 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/separation.md)，其余自旋的普通代价为任意 $m$ 的逆幂。具体在保留带内 $M\ge |pr|/(C\log m)$ 且 $|2j/M|$ 离零，故 $|j|>4$ 自动满足。证明完毕。

## 标记不依赖子列

记 $\mu$ 的共同交换表示中的概率为 $\rho$。在原始放大样本 $\eta_r=r^2\rho|_{\mathbb R^\times}$ 上，以 $Z_r$ 的平方作权。令 $\mathfrak b_r$ 为将该权乘以 $\eta_r(dx)$ 后按 $(x,z)=(x,\eta_r(\{x\}))$ 推前所得的测度。由 07 [标记 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/mark.md)，在任一多次取样共同子列上，离零位置紧段的测试给出极限 $\mathfrak b$，其 $x$ 边际为 $c\,dx/x^4$，$c=3D/4$。其所有标记矩在离零位置紧段上一致有界。

实际上有同一个 $[0,\infty)$ 上的有限正测度 $\sigma$，使
$$
  \boxed{\quad
    \lim_{r\to+\infty}\int H(x,x^2 z)d\mathfrak b_r(x,z)
        =\int_{\mathbb R^\times}\frac{dx}{x^4}
                                \int H(x,t)d\sigma(t) .
       \quad}                                                       \tag{2}
$$
允许 $H$ 连续，有离零紧位置支撑，对 $t$ 至多固定多项式增长。

任取两条多次取样共同子列 $r_n,s_n\to+\infty$，相应极限为 $\mathfrak b,\mathfrak b'$。令 $p_n=-s_n$。式 (1) 将 $W_{-s_n,r_n}(g)$ 变为 $W_{-r_n,s_n}(g)$ 乘一枚与 $M,j$ 强对易的酉，普通误差趋零。由[质量律 (1)](mass.md#结论)，对任意 $g$ 和 $l\in C([0,\infty])$，
$$
     \int |g(x)|^2 z\,l(z^{-1/2})d\mathfrak b(x,z)
       =\int |g(x)|^2 z\,l(z^{-1/2})d\mathfrak b'(x,z).
$$
极化及紧集上的分离测试决定 $z>0$ 全部测度。在 $z=0$ 的余量由已知共同边际决定。因此两子列标记相同。任一列均可提取多次取样共同子列，故有整列极限。大标记端由高一阶矩支付。

对固定 $a>0$，伸缩换元给
$$
       \mathfrak b_{ar}=a^3
           \big((x,z)\mapsto(x/a,a^2z)\big)_*\mathfrak b_r .
$$
确实 $Z_{ar}$ 的平方贡献 $a$，$\eta_{ar}$ 换元多付 $a^2$，详见 07 [多次取样末段](../../20261211-ising-c4-07-radial-comparison/wave/multiple.md#有限质量比例的代价)。坐标 $t=x^2z$ 不变。取极限后对每个 $t$ 窗，$x$ 的边际在正、负开半轴分别为常数乘 $dx/x^4$，以对数坐标的平移不变性即可。用横反射与实结构使两常数相同，得到 (2)。特别有
$$
    \boxed{\qquad
        \sigma([0,\infty))=c,\qquad \int t\,d\sigma(t)=d_2,\qquad
                    \int e^{b\sqrt t}\,d\sigma(t)<\infty
                            \quad\text{对某个 }b>0 .
        \qquad}                                                    \tag{3}
$$
第二个等式由精确同点极限。指数矩可先限 $1\le |x|\le 2$，第 $k$ 阶矩用 $\int\eta(\{1\le|x|\le2\})^{k+1}d\Pi$ 乘 $4^k$ 支付，再用[多次取样 (2)](../../20261211-ising-c4-07-radial-comparison/wave/multiple.md)及 $\cosh$ 级数。故 07 [高次全对角 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/mark.md)也可去掉子列，第 $k$ 次重复读数的密度为 $|x|^{-2k-2}\int t^{k-1}d\sigma(t)$，$k\ge2$。

## 整列质量律

在[质量律 (1)](mass.md#结论)的符号条件下，对任意 $f\in C_b([0,\infty)\times\mathbb R)$，
$$
   \boxed{\quad
    \lim_{|p|,|r|\to\infty}
        \langle W_{p,r}(g), f(M/|pr|,2j/M)W_{p,r}(g)\rangle
        = \int\frac{|g(x)|^2}{x^6}dx
               \int_{t>0}t f(|x|/\sqrt t,x)d\sigma(t) .
       \quad}                                                       \tag{4}
$$
这是 (2) 对任意子列的应用。质量二次矩的两符号平均也可在[质量律 (3)](mass.md#结论)中直接代入 (2)，即 $d\mathfrak b$ 换成 $x^{-4}dx\,d\sigma(t)$，$z=t/x^2$。在 $M/|pr|$ 趋于无穷的部分，平均能量系数为 $\sigma(\{0\})$。

**界限。** $\sigma$ 的唯一性并不自动确定整个样本控制测度 $\Pi$。这里只确定以单个原子位置、质量及一次余量为标记的测度。未得到 $\sigma(\{0\})=0$ 或原来的零参数泄漏 $B=0$。
