# 一列稀疏层距上的四次对数阈值

## 结果

固定[题定](../../../problem.md)最近邻临界零场无限格自由态，在同一个原格上取
$$
 \begin{aligned}
     P_i(x)&=\tfrac12 \sigma_x(\sigma_{x-e_i}+\sigma_{x+e_i}),\\
     D&=P_3-\tfrac12(P_1+P_2),\qquad
     S_D(n)=\sum_{y\in\mathbb Z^2} E[D(0)D((y,n))].
 \end{aligned}
$$
$S_D(n)$ 对充分大整数 $n$ 有限且非负。沿用[一步响应](step.md)、[固定定标][unit]、[横面和][area]、[磁矩速度][speed]的全部候选前件，特别采用 C 及固定端的径向识别。则
$$
 \boxed{\displaystyle
      \liminf_{n\to\infty}(\log n)^4 n^4 S_D(n)=0
          \quad\Longrightarrow\quad
            R^\Delta Z_R\longrightarrow A\in(0,\infty).}            \tag{1}
$$
这里只需一列任意稀疏的层距，不先指定指数或极限场。更精确地，在这些前件下，左端等价于分块状态指数趋近固定点，也等价于 $S_D(n)=O(n^{-4-\eta})$ 对某个 $\eta>0$ 成立。**纯幂是其推论，未证与其等价。**

记 $\tau=\log B$，$t_j=\log R_j$。令 $l_D>0$ 为[固定定标 (1)][unit]的格剪切常数。用[慢支 (1)](tangent.md)的 $w_j=|f(x_j)|$，范数为球面二次规范。在慢支上取得更具体的结论
$$
 \boxed{\qquad
           n^4 S_D(n)
              =\frac{\pi l_D^2}{8\tau^2}w_j^2(1+o(1)),
                \qquad t_j\le\log n<t_{j+1}.                       \tag{2}
       \qquad}
$$
余量在所示整个倍率段一致。公式 (2) 的右侧还会在下一节以后给出不依仪器的二次漂移版本。

## 归一后的迹插入

用[最近邻横面和 (5)–(9)][area]的迹窗和记号 $a(t)$。即对 $R=e^t$，取[固定定标 (3)][unit]的 $A_R(z)=\mathcal A_R(I;z)$，把 $\sum_z H(z/R)A_R(z)$ 预测给四倍立方外，在单位立方紧支的 $\|H\|_{C^6}\le1$ 上取二次范数的上确界。参数在[幂精度稿][rate]及[固定定标 (3)–(4)][unit]中共同取定，幂宽 $s/R$ 取同一充分慢的衰减幂。两处截断参数 $M$ 的幂可不同，对分离小片由[换格 (2)][window]的任意阶截断余量只产生固定负幂误差。固定倍率改变模板亦然。

若 $Q$ 是实际唯一固定端，对某一张有限分离窗表 $\mathcal P$ 和 $\rho>0$，
$$
      a(t)\le C e^{-\rho t}+
          C\sup_j e^{-\rho|t-t_j|}
                  \max_{\mathbf h\in\mathcal P}
                         |F_{j+1}(\mathbf h)-F_j(\mathbf h)| .       \tag{3}
$$
这是[磁矩速度 (2)–(5)][speed]的单倍率版本。说明将该稿的两倍率换成 $B$ 所需的量词。若任何表、任意小 $\rho$ 都无此上盖，按递增稠密表取反例，再取 $a(s)e^{-\rho |s-t|}$ 的 $1-o(1)$ 近似峰。所得 $a(s)$ 压过全部固定负幂误差，两侧每个固定对数距离的窗上盖均为 $(1+o(1))a(s)$，全域有 $e^{\rho|\cdot-s|}$ 余量。按[峰列][peak]和[双向谱][spectrum]，有非零 $v\in E$，前稿 (4) 的导数除以 $a(s)$ 在紧区间趋于同一 $\mathcal L_v$。光滑挖孔和[分离窗 (2)](contact.md)的硬挖孔相差每条磁腿同一常数，在商中消失。取包含 $s$ 的整段 $[t_j,t_{j+1}]$ 积分，全部 $\tau\mathcal L_v$ 为零，与[单射](contact.md)矛盾。这里已预置唯一尺度协变端，故不需要用两倍率先证明尺度律。


快支中，归一磁矩的一步差由[固定倍率变差 (1)][variation]指数小。故 (3) 给 $a(t)\le C e^{-c t}$。按[横面和 (3)、(5)][area]，在各距离 $L$ 以两端去窗得 $|C_{\rm tr}(x)|\le C L^{-6-\eta}$，横向求和即有 $S_D(n)=O(n^{-4-\eta})$。

在慢支上，由[一步响应 (2)](step.md)、[慢支 (1)、(3)](tangent.md)和 (3) 得
$$
      \sup_{t_j\le t\le t_{j+1}}a(t)\le C w_j,\qquad
      a(t_j+s)\le C_\epsilon w_j e^{\epsilon|s|}                    \tag{4}
$$
对每个充分小的固定 $\epsilon>0$ 成立，第二式限于所用半轴。并且对任意固定 $M$，
$$
              \limsup_j\sup_{|s|\le M}a(t_j+s)/w_j\le C
$$
的 $C$ 与 $M$ 无关，因为相邻 $w$ 的比趋一。

取任一 $j\to\infty$ 的子列，缩为 $f(x_j)/w_j\to v$，$|v|=1$。在 $R_j$ 单位对迹插入除以 $w_j$，用[峰列 (2)–(7)][peak]在分离配对上取子列。这次不预置非零性。原证明中的 (2) 只用两侧每个固定倍率的共同费用上盖，(4) 正好提供这一点。$w_j\gtrsim j^{-2}$ 吸收全部幂精度误差。故极限为具有双向三次上盖的插入 $O_z$，其中 $z\in E$ 允许为零。再由[磁矩速度 (4)–(5)][speed]的逐环论证，所有分离窗的对数半径导数除以 $w_j$，在每个固定对数时间紧段上趋于 $\mathcal L_z$。两端截断的尾估计在此使用 (4) 第二式，$\epsilon$ 取小于该稿两端余幂的一半。对完整一步积分，用[一步响应 (2)](step.md)比较，
$$
                         \tau\mathcal L_z=\mathcal L_v .
$$
于是
$$
                        z=v/\tau,\qquad |z|=1/\tau .                \tag{5}
$$
这确定了分块和迹窗之间的单位。仅需自配对时，若两边一开始用相反号的源约定，(5) 中的模不变。

## 两端与横面

采用[原函数 (2)–(3)][primitive]的 $C_{\rm tr}$ 和[横面和 (3)、(5)、(8)][area]。按同一列，局部一致于 $x\ne0$，
$$
       R_j^6 C_{\rm tr}([R_jx])/w_j^2
                \longrightarrow \langle O_z(0)O_z(x)\rangle
                   =\tau^{-2}|x|^{-6}.                            \tag{6}
$$
确实先对固定分离小窗用强核将两端弱代表同时传递，再以任意阶缩放差分界去窗。固定模板到原函数间的 $O(R_j^{-6-\eta})$ 误差可直接吸收。二点系数用[球面内积约定][ward]。在 $|x|\ge c>0$ 上，用 (4) 第二式和[横面和 (5)][area]给左侧 $C_c|x|^{-6+2\epsilon}$ 上盖。

横面的精确恒等式是
$$
            \sum_{y\in\mathbb Z^2}C_{\rm tr}(m,y)
                          =4S_D(m+2d-2)/l_D^2 ,
$$
$d$ 是原函数固定的整数位移。对任意 $n/R_j\to\lambda\in[1,B]$，取 $m=n-2d+2$，以 (6) 和横向可积上盖得到
$$
  \frac{4 R_j^4 S_D(n)}{l_D^2 w_j^2}
       \longrightarrow \tau^{-2}\int_{\mathbb R^2}
                     (\lambda^2+|y|^2)^{-3}d^2 y
              =\frac{\pi}{2\tau^2}\lambda^{-4} .
$$
右端不依赖 $v$，故 (2) 成立。慢支中 $\log n\sim j\tau$，$w_j\ge c j^{-2}$，不可能满足 (1) 左侧，完成判据。

## 不依赖分块的三个可能值

将固定端维数三标量的三点系数写成对称三线性型 $C$，二点取球面内积。用 $C^\sharp(u,u)$ 表按此内积将末槽升起。由[源变换 (2)][change]及[球面共轭 (3)–(4)][sphere]，
$$
                   f_2(x)=2\pi\tau C^\sharp(x,x).                   \tag{7}
$$
这里 $f_2$ 是二次齐次项，已含 Taylor 因子。确实两个维数三标量的相对坐标积分，在第三枚同能标量上有径向留数 $4\pi C$。取纯伸缩 $B$ 后，正则化因子 $B^z-1$ 在零的一次系数为 $\tau$，故源流的二阶导数为 $4\pi\tau C^\sharp$。从源流换回中心坐标的一次项为恒等，高阶坐标变化不改变切于恒等的二次漂移。双曲图的二次差也被 $\Pi(DT(0)-I)$ 杀掉。由此得 (7)。

因此 $(\log n)^4 n^4 S_D(n)$ 在扩充非负轴上**总有极限**。

* 在快支上为零。
* 在慢支且 $\ell>3$ 时为正无穷，由 (2) 和 $w_j\gtrsim j^{-1-1/(\ell-2)}$。
* 余下 $\ell=3$，令 $u$ 为[极限方向](tangent.md)。由该稿 (2) 与 (7)，$C^\sharp(u,u)=C(u,u,u)u$，$C(u,u,u)<0$，且 $b=-1/(2\pi\tau C(u,u,u))$。这时
$$
 \boxed{\begin{aligned}
       \lim_n(\log n)^4 n^4 S_D(n)
                      &=\frac{l_D^2}{32\pi\, C(u,u,u)^2},\\
       \lim_{R\to\infty}\frac{\log(R^\Delta Z_R)}{\log\log R}
                      &=-\frac{2 c(u)}{C(u,u,u)} .
 \end{aligned}}                                                       \tag{8}
$$
第二式用[磁增益 (1)](step.md)、$\sum |x_j|^2<\infty$ 及[有限阶归约](jet.md)。第二行极限为零时仍需判断更慢的修正。第一行的可能正有限数值只有有限多个，由[方向稿](tangent.md)中 $(\ell,a)$ 的有限性与 $a=-2\pi\tau C(u,u,u)/3$ 即知。若 $C$ 恒为零，这一分支不存在。

在快支以外，(2) 还给出 $S_D(\lfloor\lambda n\rfloor)/S_D(n)\to\lambda^{-4}$，正紧倍率上一致。因此只要这份非负最近邻横面和在某一固定倍率上的比值不趋于该值，也足以得纯幂。这里的比值只在分母最终非零时使用。

[unit]: ../../20261212-ising-trace-ward/unit.md
[area]: ../../20261212-ising-trace-ward/area.md
[primitive]: ../../20261212-ising-trace-ward/primitive.md
[speed]: ../../20261211-conformal-locality/choice/variation/speed.md
[window]: ../../20261211-conformal-locality/choice/drift/window.md
[rate]: ../../20261211-conformal-locality/choice/drift/rate.md
[peak]: ../../20261211-conformal-locality/choice/drift/peak.md
[spectrum]: ../../20261211-conformal-locality/choice/drift/spectrum.md
[variation]: ../../20261211-ising-c4-07-radial-comparison/orbit/length.md
[ward]: ../../20261211-ising-c4-07-radial-comparison/sphere/ward.md
[change]: ../../20261211-ising-c4-07-radial-comparison/sphere/change.md
[sphere]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
