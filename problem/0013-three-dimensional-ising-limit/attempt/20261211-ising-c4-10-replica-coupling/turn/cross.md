# 成割以后各端的方向偏差

ising-max-10，Lacia。采用[双号表 (1)–(3)](joint.md)（9690be46）、[无符号量 (1)–(5)](unsigned.md)（21181a75）、[应力插入 (1)](insert.md)（4f488349）及各自候选输入。应力壳、分离解析性和热差的局部上盖用 t16w [分离](../../20261211-conformal-locality/stress/separated.md)、[核 (1)](../../20261211-conformal-locality/stress/kernel.md)与 t16v [热插入 (1)–(3)](../../20261211-tangent-uniqueness/thermal/insertion.md)、[热幂 (1)](../../20261211-tangent-uniqueness/thermal/wedge.md)（Git blob dcfc6e9d、a21c55d6、7743ffd3、63c3ef70）。以 $\mathcal E$ 记同一磁切线的热插入，热窗取径向。下文只取分离核。

## 一次法向差

仍取 $z=m e_2+R e_3,\ m/R\to s>0$，$r=\sqrt{1+s^2},\, n=(s e_2+e_3)/r$。沿实现该磁切线 $X$ 的整数列，令
$$
   M_X(r,n)=\partial_1\langle T_{12}(0)\mathcal E(x)\rangle
                               \big|_{x=rn},\quad
   H_X(r)=-E_X'(r)/r,\quad
   \epsilon_R=R\lambda_R k_R .
$$
导数在热端，$E_X$ 是热二点。记成割条件下的两端负颜色如双号表稿，$\delta=\eta_e\eta_f$。则
$$
 \boxed{\begin{aligned}
  \lim_R\frac{R\lambda_R}{k_R}E[U_e h_f]
     &=\frac{M_X(r,n)}{\sqrt{t_X(1)}},\\
  \lim_R\epsilon_R^{-1}E\eta_e
     &=-\lim_R\epsilon_R^{-1}E\eta_f
       =\frac{M_X(r,n)}{\sqrt{t_X(1)}H_X(r)},\\
  \lim_R\epsilon_R^{-2}E\delta
     &=\frac{t_X(r)-s^2v_X(r)}
             {(1+s^2)t_X(1)H_X(r)} .
 \end{aligned}}                                                      \tag{1}
$$
特别两枚号的联合律以 $O_s(\epsilon_R)$ 总变差逼近两枚独立公平号。若 $X$ 固定，则 (1) 的第二行极限为零，见[混合谱](credit.md#两份标量的正谱)。该断言不要求全部切线固定。$\epsilon_R\to0$ 有正幂上盖。第二行的常数在紧比例上统一有界，理由见下节。

## 传递热端

记 $Y_R$ 为 $\lambda_R$ 乘一枚沿第二轴的格键减均值，中心相对根的坐标以 $R$ 为单位。在任一分离紧段，
$$
        E[(U_e/k_R)Y_R(x)]\longrightarrow
                      \langle T_{12}(0)\mathcal E(x)\rangle/
                                            \sqrt{t_X(1)}.          \tag{2}
$$
先将热端换成热插入稿的中心化磁平方 $V_{R,h}$。在热端固定小比例立方边界上，二者之差的条件上确界为 $O(h^\gamma)$，由该稿 (3)。根先给定自己的小比例立方边界，二次范数除 $k_R$ 有界。两立方不交，两份边界替换可同时使用。对固定 $h$ 的磁平方，用应力插入稿 (1)，双磁点对角附近可舍。具体用格平方的 Wick 上盖，概率窗乘上两点相距小于 $\tau$ 的指示后，二次矩趋零（先格极限再 $\tau\downarrow0$）。每个配对受相应两点核乘积支配，格胞上有可积上盖 $C_h\prod |x_i-x_j|^{-2\beta}$，对角集零测。根点仍付同一条件范数费用。故 (2) 右端是 $h\downarrow0$ 的磁平方代入极限，收敛有正幂误差。这个步骤同样适于全部分量 $T_{ij}$。对不经原格 $U_e$ 读出的分量，可直接在连续端用应力小壳代表与两份磁平方配对。其差 $O(h^\gamma+h'^\gamma)$ 先对外部有界磁柱由热插入稿传递，再由外部可测的有界壳代表逼近，外部测试的费用只为一次范数。

由热平方的径向性，所得混合核旋转协变，且应力端在分离处守恒。后一项先对磁平方用 Ward，再取一致极限。对混合核、热二点可用任意足够小局部壳代表，沿用核稿的反射压缩，或用两份相隔正距的热平方的反射范数上盖，得分离解析性。更具体地，固定时间方向使两支撑有空隙，磁平方的反射二次范数在两侧各留空隙后由热插入稿 (3) 在两端各用一次有界，两份平方之差则多 $O(h^\gamma+h'^\gamma)$。因此可直接传递正时间半群配对。取三个独立方向即可。对长度 $r\ge1$，若 $d_X(r)=\lim_R P(1,\lfloor rR\rfloor)/P(1,R)$ 不存在，可用上极限代替。按固定小比例壳，热插入范数至多 $C d_X(r)$，由热插入稿 (3) 在半径 $c r R$ 给出，也可先在 $rR$ 单位换算 $\lambda_R/\lambda_{\lfloor rR\rfloor}$。热幂和严格磁上幂给 $d_X(r)\lesssim r^{-1-\eta}$，故
$$
    |\langle T_{ij}(0)\mathcal E(x)\rangle|\lesssim r^{-4-\eta},
              \qquad E_X(r)\lesssim r^{-2-2\eta}\quad(|x|=r\ge1).
                                                                    \tag{3}
$$
正紧段上全部固定阶导数一致有界。

最后在 (2) 取第一轴一格差。沿 $e_3,e_3+e_1$ 均有正比例间隙，两侧反射范数归一后有统一上盖，应力方格的镜像仍为格对称后的同一读数，热键仍为横键。故各自二阶格差为 $O(R^{-2})$，如应力插入稿 (2) 先换成固定小宽差商，再用 $\nabla_1=\tau_{-e_3}(\nabla_{e_3+e_1}-\nabla_{e_3})$。$h_f$ 是正侧减负侧，给 (1) 首式。另两式按双号表稿 (2) 和无符号量稿 (4)–(5) 代入。
