# 两类含中心四次项各自的半空间接触

用原两枚非负磁窗，切口法向为 $n=e_3$，平移沿 $q=e_1$。上、下端分别为 $y,z$。所有读数含原 $R/2$ 权，按先平面后高度的物理耗尽求和。以 $A_a,A_o$ 表示含中心的四对相邻横邻、两对相对横邻各自的完整半空间四次读数除以 $4b_a,2b_o$。两个原系数 $b_a,b_o$ 均正。令 $\mathcal D^+=\mathcal B_4^++\mathcal B_6^+=\mathcal C_R-rN_1$。在原无限自由态，每个足够大的合法格距均有
$$
 \frac{\mathcal C_R}{40}<\lambda\mathcal D^+-A_s
 \le (\lambda+D/4)\mathcal C_R,\qquad s=a,o,                         \tag{1}
$$
左边的严格号取在 $\mathcal C_R>0$ 的尺度。在有正接触下界的尺度，若 Ward 匹配，这两类原四次项分别都须贡献负的阶一量。每类都含其六点全连通和所有两端放置的 $(3+1)(1+1)$ 分裂。以下同时求出两类的差额。

## 原星上的两种横邻对

写 $t=\tanh\beta_c,\ d_0=t^{-1}-t,\ D=d_0^2$，$p$ 为真空高温图上一根指定星键为奇的概率，$u=G(e_1)=t+d_0p$。令 $g_a=G(e_2+e_3),\ g_o=G(2e_2)$。给定中心 $X$ 的四枚横邻奇边集 $J$，记 $\ell=|J|$，$v_s(J)$ 为该类横邻对中两根皆奇的比例。轴向奇边差为 $m_X=b_{X,-q}-b_{X,+q}$。以 $H_R(J)$ 表示上端 $X=y$ 的带权 $d_0m_y$ 读数，则所有偶数 $|J|$ 的 $H_R(J)\ge0$，其和为 $\mathcal C_R$。这是在过 $y$ 的固定面删四横键后用铁磁性得到的逐端点结论。[星键换源与磁端正性](four-odd-bond-balance.md)

一对横邻 $i,j$ 的局部 Wick 项为 $d_X[\sigma_X(c_i c_j-g_s)-u(c_i+c_j)]$，其中 $c_i=\sigma_{X+i}$。沿星键换源后，去掉公共的 $d_0m_X$，在对内平均，所得乘子是
$$
 F_s(J)=t^2-2tu-g_s-Dp\ell/2+Dv_s(J).
$$
非磁端有 $m_X\ne0$ 时 $\ell=1,3$，对应的 $v_s$ 恰为 $0,1/2$。两类的斜率都为 $(F_s(3)-F_s(1))/2=D(1-2p)/4$。原总余项的乘子是 $\mathbf1_{2\mid\ell}-A-B(4t+d_0\ell)$，其中 $-Bd_0=r>0$。故取
$$
 \lambda=\frac{D(1-2p)}{4r},\qquad \eta=\lambda-D/4 .
$$
在 $A_s-\lambda\mathcal D^+$ 中，非磁端乘子为常数。对每条完整 $q$ 线，常数乘 $m_X$ 经真空扣除望远镜为零。耗尽次序及边缘键协方差的控制同[含中心的两类原读数](transverse-pair-contact.md)。唯一剩下的上端乘子是 $D[v_s(J)-(\ell-1)/4]-\lambda$。记 $H_a,H_o$ 为 $\ell=2$ 且 $J$ 属相邻或相对对时各自的 $H_R(J)$ 之和。逐个代入 $\ell=0,2,4$ 给
$$
 \begin{aligned}
 \lambda\mathcal D^+-A_a&=\eta\mathcal C_R+\tfrac D4(H_a+2H_o),\\
 \lambda\mathcal D^+-A_o&=\eta\mathcal C_R+\tfrac D2 H_a .
 \end{aligned}                                                        \tag{2}
$$
在 $L_c>0$ 分支，各 $H_R(J)/\mathcal C_R$ 在非零接触尺度有与窗口无关的固定极限，由[固定面偶记录的偶极公式](native-sextic-contact.md)直接给出。式 (2) 本身不需要该分支。

## 用真空星腔给公共差额定号

在真空的六枚星键中，选定含一对相反方向的三元组，令 $h$ 为其奇边数为奇的概率。翻转这三键给 $1-r=2h$。按六枚星键的真实偶奇边集分型，令 $P_2$ 为恰有两条且相邻的概率，$P_4$ 为恰缺两条且缺边相邻的概率。对十二个三元组平均得 $h-p=(P_2-P_4)/3$。具体地，这两类对 $h-p$ 的贡献分别为 $1/3,-1/3$，空、满、两条相对、缺两条相对的贡献都是零。[三元组轨道表](native-sextic-contact.md)

删去中心的六条星键。记 $b$ 为删图两斜邻的二点矩，$v$ 为缺一对斜邻后剩下四邻的矩，$\pi$ 为原真空星全空的概率。恢复六条边的高温展开逐集给
$$
 P_2-P_4=12\pi t^2(b-t^2v),\qquad
 \pi\ge(1+15t^2+15t^4+t^6)^{-1}.
$$
绕中心的两键路给 $b\ge t^2$。删图保持斜镜对称，斜邻二点支配相对邻二点；四点的 Wick 上界给 $v\le\min(1,3b^2)\le2b$。[删中心后的比较](star-crossing-bound.md)
因而
$$
 \eta=\frac{D(P_2-P_4)}{6r}
 \ge \frac{2(1-t^2)^2t^2(1-2t^2)}{1+15t^2+15t^4+t^6}>\frac1{40}.     \tag{3}
$$
最后用 $1/5\le t<253/1000$，在正因子中分别取端点即可。[原临界耦合界](source-exterior-deficit.md) 式 (2) 和 $H_a+H_o\le\mathcal C_R$ 给出 (1)。

与[纯横邻四次漂移的界 (8)](source-crossing-drift.md)及[原六次的界 (1)](native-sextic-contact.md)合用，若 $\mathcal D^+=o(1)$ 且 $\mathcal C_R\ge c>0$，四个原族的符号依次为相邻含中心负、相对含中心负、纯横邻四次正、六次正。纯横邻族的裸漂移为负，其原系数 $b_-<0$。这组必要条件仍留下同一个物理切面量 $rN_1-\mathcal C_R$。
