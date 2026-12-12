# 单个纵频的归一比较

ising-10（t17r）内部稿。沿用[磁窗夹角 (1)–(4)](packet.md)和[一倍率共线判据](collinear.md)的候选输入。此处在真面上使用纵向平移不变的权，因而可在选窗时**去掉全部指数系数**。只在取完每个频率的归一夹角后，才在一段中求平均。下面的极限在频率段上按一次范数取得。

## 真面检验

固定任意 $L>1$，取[前稿](packet.md#真面上的检验)的 $\chi$。在同一枚实际切线上写
$$
     q_j(y)=j^{-1}+\chi(y/j)y^2,\qquad
     S_{R,j}=\exp[-(L-1)\mathcal L_{q_j}/R].
$$
$\xi$ 是高度零的整张记录。取两枚有界正高度预测
$$
       V_1=S_{R,j}E[X(0,0,R/2)\mid\xi],\qquad
       V_2=E[X(0,0,R/(2L))\mid\xi] .
$$
有界壳代表可按正高度预测取。$P_x$ 为纵向平移的动量。记
$$
 \begin{aligned}
       m_{ik}(dn)&=\langle V_i,\mathbf1_{\{P_x\in dn\}}V_k\rangle,\\
       c_{ik}(n)&=\frac{d m_{ik}}{dn},\qquad
       J_{R,j}(n)=1-\frac{|c_{12}(n)|^2}{c_{11}(n)c_{22}(n)} .
 \end{aligned}
$$
相应的测度也可取平移相关函数 $\langle V_i,e^{ixP_x}V_k\rangle$ 的 Fourier 谱测度。两份原始磁预测有绝对连续的谱，且谱密度严格正，由[单磁坐标](../../20261211-ising-c4-05/boost/spin.md#结论与单位)直接积分。$\mathcal L_{q_j}$ 由纵向平移不变的闭型给出，故 $S_{R,j}$ 保持纵向谱片且单射。这给 $m_{11}$ 的绝对连续性和几乎处处的严格正，交叉项用谱 Cauchy。故 $0\le J_{R,j}\le1$ 几乎处处。

对任一 $0<a<b<\infty$，有
$$
 \boxed{\begin{aligned}
    \lim_{j\to\infty}\lim_{R\to\infty}J_{R,j}(Rt)
        &=1-\frac{|\langle e^{-(L-1)tK}g_t,g_{Lt}\rangle|^2}
                    {\|e^{-(L-1)tK}g_t\|^2\,\|g_{Lt}\|^2}
                         \quad\text{于 }L^1([a,b],dt),\\
   X\text{ 有尺度律}
       &\ \Longleftrightarrow\
       \lim_{j\to\infty}\lim_{R\to\infty}\int_a^b J_{R,j}(Rt)\,dt=0 .
 \end{aligned}}                                                      \tag{1}
$$
这里 $K=\Lambda^2$，$g_t=J[e^{-m^2/(4t)}]$。第二行直接由[单条轨道判据](collinear.md#单条轨道的加强)。非固定时右边的极限函数只有局部有限的零点。确实分子分母在正轴实解析，分母严格正。故在任何正测度 Borel 子集上取积分，也能完成检验。

## 纵向无截断的半群

设 $q_j^0(y)=\chi(y/j)y^2$，$C_j\ge\|q_j^0\|_\infty$。对 $N>2j$ 以
$$
 \begin{aligned}
    f_-(x,y)&=j^{-1}+\chi(x)q_j^0(y),\\
    f_+(x,y)&=f_-(x,y)+C_j[1-\chi(x)\chi(y/N)]
 \end{aligned}
$$
夹住 $q_j$。两端均为正常数加紧支光滑窗。由[前稿的强预解收敛](packet.md#正法向半群的推进)，对 $f_\pm$ 有
$$
     (1+R^{-1}B_\epsilon\mathcal L_{f_\pm}B_\epsilon^*)^{-1}
           \longrightarrow \left(1+b_{\rm ph}\int f_\pm(0,y)
                                    \lambda(dy)\right)^{-1}
                           \quad\text{强收敛}.
$$
这里用 $b_{\rm ph}$ 记正光动量，以免与区间右端混同。两端型均以 $\operatorname{Dom}\sqrt A$ 为域，故对中间预解式有反序夹逼。下权的极限正是 $q_j$ 所需者，上权的极限令 $N\to\infty$ 也强趋它。中间预解式与下权预解式之差取负号为正压缩，期望趋零即给其在每个向量上强趋零。因此
$$
          B_\epsilon S_{R,j} B_\epsilon^*
             \longrightarrow
        \exp\!\left[-(L-1)b_{\rm ph}\int q_j(y)\lambda(dy)\right]
                           \quad\text{强收敛}.                      \tag{2}
$$
这一论证用预解式的单调性，未给两个法向热半群套用算子序。再送 $j\to\infty$，由共同位置谱得到[前稿 (2)](packet.md#正法向半群的推进)同一极限。

## 移动的频率谱

仅在证明中把 $V_i$ 分别乘以
$$
        \varphi(P_x/R)e^{h_i P_x},\qquad
        h_1=R/2,\quad h_2=R/(2L),
$$
其中 $\varphi\in C_c^\infty((0,\infty))$ 在 $[a,b]$ 上恒一。因为 $S_{R,j}$ 与此乘子对易，得到的正是[前稿 (3)](packet.md#同一倍率下的两磁波)的两枚窗，第一枚另有 $S_{R,j}$。紧支区间换成任一正紧段时该稿的支配收敛证明不变。每个纵频处两向量分别乘了非零标量，归一夹角保持。将两向量同时作 $B_\epsilon$，由 (2) 得到强极限。此后 $P_x/R$ 改为
$$
              p_\epsilon=b_{\rm ph}-\epsilon^2 a_{\rm ph},
         \qquad
              a_{\rm ph}=(k^2+M^2)/(2b_{\rm ph}) .
$$

说明对交叉谱也有总变差收敛。因谱投影有共同范数上盖，两个向量强收敛时可先换成极限向量，误差在总变差下趋零。在 $b_{\rm ph}>0$ 的光向表示中，将内部空间按质量 $M$ 分解，$p_\epsilon$ 只需把 $b_{\rm ph}$ 按
$$
          z\longmapsto z-\epsilon^2(k^2+M^2)/(2z)
$$
推前。固定 $k,M$ 后，这是严格递增的光滑映射，在每一正紧段以一阶导数一致趋于恒等。对 $dz$ 的任一可积密度，其推前按一次范数趋原密度，先取正紧支连续函数再稠密逼近即可。对固定两向量，交叉密度在整个 $db_{\rm ph}\,dk$ 与内部质量分解上可积，$1/b_{\rm ph}$ 已计入密度。故先逐 $k,M$ 再支配收敛即可，完全无需质量测度相对于 Lebesgue 有密度。极限向量均支在 $b_{\rm ph}>0$。上述论证对两次范数密度及交叉密度一同成立。

于是固定 $j$，三份密度在 $[a,b]$ 上按一次范数收敛到对应极限向量的光动量谱密度。两份对角极限密度几乎处处严格正，因为逐个光动量的指数乘子单射，原始热波非零。故归一夹角依测度收敛，再由 $[0,1]$ 上盖得一次收敛。$j\to\infty$ 时同样处理，这时谱变量已固定。用[前稿的横向 Gaussian (4)](packet.md#同一倍率下的两磁波)逐光动量相消共同因子，得 (1)。

未证真实的平均缺口趋零。高频未归一预测的谱密度可以极小，不能从未归一内积的绝对误差推出这里需要的夹角估计。
