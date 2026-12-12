# 小菱形真空态的 Bures 距离

固定[真面伸缩 (1)–(6)](score.md)的实际切线 $X$，其短距归一极限为有尺度律的 $Q$。写 $Z_s=e^{s\Delta}X(e^s\,\cdot)/A$，$Z_{-\infty}=Q$。采用[局部等价](equivalence.md)、[共同零时面代数 (2)](screen.md)、[态范数 (1)](state.md)、08 [远面投影 (1)–(4)](../../../20261211-ising-c4-08-even-spectrum/screen.md)及各自候选上游。取
$$
              \int_0^1 w(u)\frac{du}{u^2}<\infty,\qquad
         w(u)=u^3\|E_X[\Theta(0)\mid\mathcal E_u]\|_2 .
$$
在固定有界开片 $O$ 的共同代数上记 $\omega_s$ 为 $Z_s$ 的真空态。Bures 距离按共同表示中两枚单位实现向量距离的下确界取值。则
$$
 \boxed{\begin{aligned}
        |\omega_v(B)-\omega_u(B)|&\le
           \int_u^v L_*(e^s)\sqrt{\omega_s(B^2)}\,ds
                           &&(B=B^*,\ -\infty\le u\le v),\\
        d_{\rm B}(\omega_{\log R},\omega_{-\infty})
                    &\le \tfrac12\int_0^R L_*(r)\frac{dr}{r}=o(R)
                           &&(R\downarrow0).
 \end{aligned}}                                                     \tag{1}
$$
$L_*(r)=o(r)$ 局部有界。若 $w(u)=O(u^a)$，$a>1$，则两处小量均可换成 $O(R^\nu)$，其中 $1<\nu<\min(a,2\alpha,p_*)$，$\alpha$ 是磁滑动幂下界指数，$p_*>1$ 为[严格贴壁臂](../../surface/arm.md)的指数。第一式是局部态导数的 Fisher 型上盖。仅用原先的态范数上盖开方会损失一半指数。

## 上半空间的远壳

在 $X$ 的真实单位上计算。记 $D_h$ 为半宽 $h$ 的零时方片，$P_S$ 为给定片迹 $S$ 的投影。取 $p$ 严格介于一和 $\min(2\alpha,p_*)$ 之间，在幂版再使 $p>\nu$。若 $z$ 在半径 $h/2$ 的局部自伴真空波所张闭实空间，居中且翻号偶，$G$ 为距离原点至少 $d>C h$ 的开上半空间资料读数，则
$$
                 |\langle z,G\rangle|
                      \le C(h/d)^p\|z\|_2\|G\|_2 .                  \tag{2}
$$
内积把 $z$ 当作全零时面的二次函数。与 08 [远面投影 (4)](../../../20261211-ising-c4-08-even-spectrum/screen.md#有正欧氏时间间隔的测试)相比，这里 $G$ 不必距整面有正距。

说明所需改动。该稿 (3) 估计给定 $D_b^c$ 后 $D_b$ 和远资料的条件相关。取 $b<d/C$，先测距零时面正距的有限柱。在原格比较中，底面已给定的站删去，只让 $D_b$ 经第一层接入上半空间。把外端全部接线到半宽 $c d$ 的上半盒外壁，$c$ 固定充分小。给定的底面可以先只给到 $C d$，该半盒内底面除 $D_b$ 外已经删去。外壁以外哪怕从下面绕行，仍须先到外壁。两组交叉比由[实场赔率](../../../20261211-tangent-uniqueness/box/posterior.md)及严格贴壁臂上盖为 $1+C(b/d)^{p'}$，其中 $p<p'<\min(2\alpha,p_*)$。按该稿 (3) 的[片迹传递](../../../20261211-tangent-uniqueness/fk/subplane.md)、扩大底片及条件鞅极限，再由柱函数稠密性传给任意上述 $G$。该稿末段用 $b$ 二幂分割条件投影的证明不变，损失一个对数后仍有 (2)。

给每个 $t>0,y\in\mathbb R^2$ 的点迹取距点 $t/8$ 处的外条件代表，记为 $g(t,y)$。可用小球边界，因给定球面后内外独立。若以体场从半径稍大处逼近，也可取仍在上半空间、半径小于 $t/5$ 的缓冲。它在整面上的条件投影即[真面得分稿 (5)](score.md#整个近窗的费用)中的 $V(y,t)$。反射侧可用完全相同的条件投影。置
$$
     G_d=2\int_{t>0,\ d<|(t,y)|\le2d} g(t,y)\,dt\,dy,\qquad
     J(d)=\int_0^{C d}w(v)\,\frac{dv}{v^2}.
$$
对同壳内任一 Borel 子集也有
$$
                           \|G_d\|_2\le C d J(d) .                  \tag{3}
$$
确实[同时观察有限组真面](screen.md#同时观察有限组真面)的近面估计在此只用一次平面。按 $t\asymp b\lesssim d$ 分层，体积至多 $C d^2 b$。相近两点用二次上盖，远于 $C b$ 的两点用分离配对 $b_X$。于是每层积分的平方范数至多
$$
         C d^2 b\left[b^{-3}w(c b)^2+
                          \int_{c b}^{C d} v^{-4}w(c v)^2\,dv\right].
$$
按 $v$ 分段，先合并 $b\lesssim v$ 的平方根上盖，再用 $w(v)/v^3$ 的单调性，有 (3)。因此积分在二次空间收敛。$G_d$ 只读距离原点至少 $c d$ 的上半空间资料。

## 大盒得分和真实局部向量

记 $R=e^s$。固定 $s$ 的有限闭段，$B$ 作用在 $Z_s$ 的表示，$z=B\Omega_s$ 搬回 $X$ 的全零时面时局部支撑在 $D_{C R}$ 的严格内部。设 $H_{n,s}$ 是 $Z_s$ 在 $D_n$ 的[真面得分](score.md#结论)，同样搬回到 $X$。对实际边长参数 $L=n R$ 有
$$
        H_{n,s}=\sum_{d\in2^{\mathbb Z}} P_{D_L} G_d,\qquad
                            \|H_{n,s}\|_2\le C(1+L) .               \tag{4}
$$
常数可依赖 $X$。$d\lesssim L$ 的层由 (3)，$J$ 在无穷端有界。$d>C L$ 时与 $D_L$ 上任意读数配对，可把点迹原代表换为半径 $c d$ 的代表，因后者仍与 $D_L$ 分离，两者关于该片的条件投影相同。由[远端费用 (6)](score.md#远端的费用)，该层投影范数至多 $C(L/d)^{2\alpha} w(c d)$。这证明求和及 (4)。

有统一估计
$$
  \lim_{n\to\infty}\langle z,H_{n,s}\rangle
         =\sum_{d\in2^{\mathbb Z}}\langle z,G_d\rangle,\qquad
  \left|\sum_d\langle z,G_d\rangle\right|
       \le L_*(R)\sqrt{\omega_s(B^2)},                              \tag{5}
$$
其中可取
$$
             L_*(R)= C\sum_{d\in2^{\mathbb Z}}
                         \min(1,(R/d)^p)\,d J(d).
$$
确实，居中与取翻号偶部不增加范数，$G_d$ 已翻号偶且均值零。(2)–(3) 直接给右侧上盖。$p>1$ 和 $J$ 有界保证尾收敛。对 $d\le R$ 用 $J(R)\to0$，对 $d>R$ 先按 $d/R$ 分档，除以 $R$ 后由可和几何级数支配，故 $L_*(R)=o(R)$。幂版取 $J(d)\le C_\nu d^{\nu-1}$，即 $L_*(R)\le C_\nu R^\nu$。

为证极限，需要局部向量在大盒内的近似。记 $z_n=B\Omega_{n,s}$ 是 $D_n$ 上的截断真空波，$\Omega_{n,s}=1$ 属于 $D_n$ 边际的二次空间，用[共同代数 (2)](screen.md#同一张零时面的代数识别)的有界片表示。把 $z_n$ 当成全平面上的片函数。则
$$
                        \|z-z_n\|_2\le C n^{-p}\|B\| .             \tag{6}
$$
取 $u=D_{C R}$ 的记录，$m$ 为 $D_L$ 内其余记录，$v$ 为 $D_L^c$ 的记录。在给定 $m$ 下，用 $u,v$ 的条件边际积，记真实条件密度的平方根为 $\theta_v(u)$。由 08 [近似常数](../../../20261211-ising-c4-08-even-spectrum/screen.md#纤维中的近似常数)的真面赔率，$\|\theta_v-1\|_\infty\le C n^{-p}$。以 $B_m$ 表共同的纤维算子，$\theta_v z=B_m\theta_v,\ z_n=B_m1$。故 $\theta_v(z-z_n)=B_m(\theta_v-1)-(\theta_v-1)B_m1$，两项的二次范数都至多为 $C n^{-p}\|B\|$。这里没有要求 $\|B\|$ 由 $\|z\|$ 控制。

现在取 $1<\gamma<p$。$d\le L^\gamma$ 时，在与 $z$ 的配对中去掉 $P_{D_L}$ 总误差至多 $C n^{-p}\|B\| L^\gamma$，用 (6) 及 (3)。$d>L^\gamma$ 的截断得分尾由 (4) 的远层估计为 $O(L^{-2\alpha(\gamma-1)})$，未截断尾由 (5) 的可和上盖趋零。收敛在有限 $s$ 段上一致，得 (5)。

## 态导数

在每个固定 $D_n$ 用 $Q$ 的片边际作共同参考测度，写 $\Omega_{n,s}$ 在此表示的像为 $f_s$，即边际密度的非负平方根。局部等价和得分的区间积分式给
$$
             \partial_s f_s=\tfrac12 H_{n,s} f_s\qquad\text{于二次空间}.
$$
具体可先选可测密度，柱积分式按单调类给 $f_s^2$ 在一次空间的绝对连续性及导数 $H_{n,s}f_s^2$。逐点加 $\epsilon$ 再取平方根，导数绝对值由 $|H_{n,s}|f_s/2$ 控制，其二次范数在有限时间段可积。故可去 $\epsilon$，并由二次连续性取全参数。乘子在两份表示间保留同一 $H_{n,s}$。

共同表示中的 $B$ 固定有界。因而 $\langle f_s,B f_s\rangle$ 的导数是 $\Re\langle z_n,H_{n,s}\rangle$。由 (4)、(6)，把 $z_n$ 换为 $z$ 在有限 $s$ 段的误差趋零。由 (5) 取极限，$|\langle f_s,B f_s\rangle-\omega_s(B)|\to0$ 也由 (6) 得到。这证明 (1) 首式。下端 $-\infty$ 由[态范数收敛 (1)](state.md#两个锐半面组确定小片上的真空态)取到。

## 转为共同向量

将 (1) 首式用于任意有限正交分解中投影的实线性组合。由[有限表论证 (2)](equivalence.md#从读数到距离)，此分解上的经典 Hellinger 距离不超过
$e=\frac12\int_u^v L_*(e^s)ds$。设两态为 $\varphi,\psi$，遂对任意严格正可逆元 $a$ 有
$$
    \tfrac12(\varphi(a)+\psi(a^{-1}))\ge1-e^2/2 .
$$
先对有限谱元逐格取算术几何平均，再作谱一致逼近。

为说明如何取同一表示，在代数上定义半范数
$$
 n(b)=\inf_{\sum x_i^*y_i=b}
                  \tfrac12\sum_i(\varphi(x_i^*x_i)+\psi(y_i^*y_i)).
$$
可拼接分解，齐次性用同步缩放。$n(1)$ 正是前式左侧关于 $a$ 的下确界。事实上 $a=\sum x_i^*x_i,\ c=\sum y_i^*y_i$ 满足以 $a,c$ 为对角、两枚非对角均为单位的矩阵正半定，故 $a$ 可逆且 $c\ge a^{-1}$。反向取唯一一对 $a^{1/2},a^{-1/2}$ 即可。Hahn–Banach 给出受 $n$ 控制且 $\chi(1)=n(1)$ 的线性泛函。改变 $x,y$ 的相反倍率得
$|\chi(x^*y)|\le\sqrt{\varphi(x^*x)\psi(y^*y)}$。
故该配对在两份 GNS 空间之间给收缩 $T$，$T$ 将 $\psi$ 侧送至 $\varphi$ 侧。配对只依赖 $x^*y$，所以 $T$ 交织两表示。在直和表示中取 $\varphi$ 的原真空和 $\psi$ 的向量
$(T\Omega_\psi,(1-T^*T)^{1/2}\Omega_\psi)$，即得内积 $n(1)$。它们距离至多 $e$，证得 (1)。此处得到的是给定有界开片上的共同实现，未将不同面的时间平移或无界截锥代数相互交织。
