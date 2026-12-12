# 线性窗的余弦调制

**候选，核对 10 端的建议。** 此页给出余弦方案所需的条件和相位。无须假设线性核非零的反例见[逐片稿](stress.md)与[整面稿](plane.md)，此处另保留只改输入窗的版本。采用两稿的记号及候选输入。

设固定紧片内 $W=\Phi((D(f_j))_j)$ 为奇光滑柱，$\Phi$ 的一、二阶导数有界，逐表 $0\le\nabla W\le w$，$w$ 固定非负光滑。取 $0<\epsilon\le1$，$\xi\ne0$，令
$$
  q_r(y)=1+\epsilon\cos(\xi\cdot y/r),\qquad
  G_r=\Phi((D(f_j q_r))_j).
$$
逐表 $0\le\nabla G_r\le2w$。$Z_{r,z}$ 为[整面稿](plane.md)的分离应力片差，连同壳代表取固定形状的缩放平移。令 $\widehat X=X(r\,\cdot)/a_r$ 是微观归一切线，置
$$
  K_r(u)=\tfrac12\mathcal L_+^{\widehat X}
                      [Z_{1,0}D(u)],\qquad
  \widehat K_r(\xi)=\int_{\mathbb R^2}e^{i\xi\cdot u}K_r(u)\,d^2u .
$$
点读数只用于分离配对，$|K_r(u)|\le C(1+|u|)^{-3}$，见[整面稿 (3)](plane.md#近端和远端)。则在任意固定紧频环内，$\theta\in\mathbb R$ 任意，
$$
 \boxed{\begin{aligned}
  \|G_r-W\|_2&=O_W(r^\eta),\\
   \frac1{2r^2}\int_{\mathbb R^2}
       \cos(\xi\cdot z/r-\theta)\mathcal L_+[Z_{r,z}G_r]\,d^2z
    &=\frac{\epsilon}{2}\operatorname{Re}
                 (e^{i\theta}\widehat K_r(\xi))\,d(W)+o_W(1).
 \end{aligned}}                                                     \tag{1}
$$
有些垂直剪切核关于一条水平轴为奇，故相位 $\theta$ 不能一律取零。

## 振荡和局域投影

对固定光滑窗 $f$，有
$$
            \|X(f e^{i\xi\cdot(\cdot)/r})\|_2
                       \le C\|f\|_{C^1} r^{1-\beta}.
$$
看二次积分的一端，距对端小于 $2r$ 的部分用 $C|x-y|^{-2\beta}$ 直接积分。其余以光滑截断沿 $\xi$ 分部一次，径向二点梯度上盖 $C|x-y|^{-1-2\beta}$，因 $2\beta>1$，费用均为 $C\|f\|_{C^1}r^{2-2\beta}$。固定支撑另一端按绝对值积分即可。这证明 (1) 首行。

设 $B$ 是微观两层的任一局部翻号奇、交换偶读数，二次范数有统一上盖，两枚微观磁荷均为 $m$。$B_z$ 以 $z$ 为中心、$r$ 为单位读取。对有界个频率 $\omega=0,\pm\xi,\pm2\xi$，
$$
    a_r\!\int f(z)e^{i\omega\cdot z/r}B_z\,d^2z
          =m S(f){\bf1}_{\omega=0}+O_{L^2}(\|f\|_{C^1}r^\eta).       \tag{2}
$$
从 $a_r B_z$ 减去 $m S(\rho_{r,z})$，$\rho$ 光滑径向概率窗。对中心距大于 $Cr$ 的配对用[两端零磁荷投影](../../20261211-ising-c4-10-replica-coupling/plane/compose.md#二次逼近及所有固定矩)，再对确定性振荡因子取绝对值，费用同[逐片稿 (5)](stress.md#固定间距倍数的求积)。中心距小于 $Cr$ 的费用为 $C r^2 a_r^2$ 乘窗上盖平方。对剩下的磨光磁窗，换元 $z=y-ru$，把 $f(y-ru)$ 换成 $f(y)$，二次范数代价 $O(r\|f\|_{C^1})$。剩余乘数为 $\int e^{-i\omega\cdot u}\rho(u)\,du$，用上面的线性窗估计即得 (2)。支撑半径和 $\|B\|_2$ 的共同界可影响常数。

## 撤孔

同[整面稿 (5)](plane.md#把整面响应传过两种选择)，积分先限固定大方片。对每个 $z$ 撤去槽中 $|y-z|\le Mr$ 的部分，记余表为 $F_z$，其变分仍由 $2w$ 控制。光滑切边可取有界逼近，固定 $r$ 先用二点可积性传递。由[分离片撤档](stress.md#每格撤去局域门)，撤后积分贡献至多 $C/M$。在全部输入槽处对 $G_r-F_z$ 展开至一次，所撤每槽二次范数 $\le C_M\|f_j\|_\infty r^2 a_r$，故二次余项费用 $O_{W,M}(r^2 a_r^2)$。一次项把近孔内的 $f_j(y)$ 换成 $f_j(z)$，费用 $O_{W,M}(r a_r)$。这步**不动** $q_r(y)$。

用 $u=(y-z)/r$，一次项里的局部翻号奇、交换偶读数由三项组成，
$$
 Z_{1,0}D({\bf1}_{|u|\le M}),\qquad
 Z_{1,0}D({\bf1}_{|u|\le M} e^{\pm i\xi\cdot u}).
$$
其微观二次范数至多 $C_M$。三项乘数依次为 $1,\frac\epsilon2 e^{\pm i\xi\cdot z/r}$，再都乘外侧余弦。完整槽处的 $\partial_j\Phi$ 与 $z$ 无关。故把这三项分别在 (2) 中积分，只有后两项与外侧反频相乘时保留常数。对应磁荷分别为截断在 $|u|\le M$ 的 $\widehat K_r(\pm\xi)$，去截断误差 $O(1/M)$。把偏导数换回 $W$ 处的值只用 (1) 首行证明中的槽误差和 Cauchy。所得主项正是 (1) 次行，先固定 $M$ 送 $r\downarrow0$，最后增大 $M$。以上均未对调制后的窗使用一致一阶位置导数界。

若 $K_r$ 在一列 $r\downarrow0$ 上有非零的局部一致极限，远尾使 Fourier 变换一致收敛，故可取一枚固定非零频率和固定相位使主项系数有正下盖。对 [10 端外层选择](../../20261211-ising-c4-10-replica-coupling/boundary/join.md#构造外端)的 $W_n$ 逐个取足够小 $r$，即可令 $p(G_r)$ 很小而有号调制积分仍有固定正下盖。若仅知道每个有限 $r$ 的 $K_r$ 不恒零，还不能直接取得共同正下盖。

例如当微观切线本身固定且有尺度律时，水平剪切的点核确实不恒零。欧氏和尺度协变、分离迹为零迫使 $\kappa(y)=c|y|^{-3}(\hat y\hat y^\top-I/3)$。若 $c=0$，则 t16w [小球通量 (7)](../../20261211-conformal-locality/stress/trace.md#小球通量)的 $q_h$ 趋零。具体地，用该稿中同一个环带 $H$，在 $h$ 单位下让中心概率窗缩到点，分离预测一致控制 $\mathcal L_X[T(H)X(\varphi_h)]\to0$，用有号首项把它换成与距离 $1/h$ 外磁窗的配对比，误差 $O(h^\eta)$。这与[局部伸缩 (8)](../../20261211-conformal-locality/stress/trace.md#局部伸缩的总和)给 $q_h\to\Delta>0$ 矛盾。故水平 $12$ 分量在两个水平坐标非零处不为零，取充分小的单片平均保留该值。这里的尺度律前提没有用于 [整面稿 (1)](plane.md)。
