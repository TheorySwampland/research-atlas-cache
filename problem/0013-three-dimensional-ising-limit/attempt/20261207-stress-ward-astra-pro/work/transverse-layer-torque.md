# 原切面位移的横向三自旋算符

在切向周期的平面上取 $q=e_1,t=e_2$，法向为 $n=e_3$。以 $X_i,Y_i,Z_i$ 表示 Pauli 矩阵，$Z_i$ 对角，$T=DKD$ 为真实法向转移，Perron 根取一。写
$$
 V_v=\sum_i Z_iZ_{i+v},\qquad D=e^{\beta(V_q+V_t)/2},\qquad
 K\propto e^{u\sum_iX_i},\qquad \tanh u=e^{-2\beta},\qquad A=K^{1/2}D .
$$
令 $\mathcal S=\sum_i(Z_iTZ_{i+q}-Z_{i+q}TZ_i)$ 为未乘 $\gamma R$ 的物理单位剪切。相邻两个真实切口之间有精确恒等式
$$
 T\mathcal S-\mathcal S T=TBT,\qquad
 B=\sum_i X_i(Z_{i+q}-Z_{i-q})(Z_{i+t}+Z_{i-t}).                    \tag{1}
$$
这把完整缓冲层的四、六次族经[整层求和](fixed-pair-full-layer.md)所得的切口差，化为同一个等时观测的固定倍数。

## 两个可交换部分

在[单位行电流的 Pauli 表示](flat-flux-calibration.md)中，设 $Q=\sum_iY_i(Z_{i+q}-Z_{i-q})$。由 $e^{aX}Ze^{-aX}=Z\cosh(2a)-iY\sinh(2a)$ 得 $\mathcal S=i\sinh(2u) A^\dagger Q A$。$[Q,\sum X_i]=0$，因为同一行上的 $ZZ$ 及 $YY$ 两种一阶差分别相消。$[Q,V_q]=0$ 则源于逐点的 $(Z_{i+q}-Z_{i-q})(Z_{i+q}+Z_{i-q})=0$。因此对 $\widetilde T=AA^\dagger$，其交换子 $[Q,\widetilde T]$ 完全来自 $e^{\beta V_t}$。设 $F_i=Z_{i+t}+Z_{i-t}$，直接共轭可得
$$
 e^{-\beta V_t/2}[Q,e^{\beta V_t}]e^{-\beta V_t/2}
 =2i\sum_i X_i(Z_{i+q}-Z_{i-q})\sinh(\beta F_i)
 =i\sinh(2\beta) B .
$$
末式用了 $F_i\in\{-2,0,2\}$。左右补回可交换的因子，得到 $[Q,\widetilde T]=i\sinh(2\beta)ABA^\dagger$。再用 $A^\dagger A=T$ 和 $\sinh(2u)\sinh(2\beta)=1$，便得 (1)。逐位置重排还给出
$$
 B=\sum_{i,s=\pm t}(X_i-X_{i+q+s})Z_{i+q}Z_{i+s}.
$$
在 $X$ 的共同本征基中，只有一条对角线上两处取值相反的面元参与，该项同时翻转另一条对角线的两处取值。

## 固定点源和穿源层

另作直接的经典计算，以固定点源 $O=\sigma_y\sigma_z$ 并保留穿源层。记 $S_p$ 为高度 $p,p+1$ 的未加权剪切，取与 $\mathcal S$ 相同的对角取向。平层 $p$ 上设
$$
 d_i=\sigma_{i+q}-\sigma_{i-q},\quad s_v=\sigma_{i+v}+\sigma_{i-v},\quad
 H_i=s_q+s_t+s_n,\quad
 E_i=\{\sigma_{i+t}=\sigma_{i-t}=\sigma_{i+n}=\sigma_{i-n}\}.
$$
重标指标给 $S_p-S_{p-1}=-\sum_i d_i s_n$，以及 $\sum_i d_i\sigma_i=\sum_i d_i s_t=0$。在后一个含 $\sigma_i$ 的恒等式中乘 $O$ 并条件化中心自旋。若 $i\in\{y,z\}$，设 $\bar i$ 为另一磁根，则相对直接用 $\tanh(\beta H_i)O$ 代替 $\sigma_i O$ 的修正为 $\sigma_{\bar i}\operatorname{sech}^2(\beta H_i)$ 的条件平均。若 $d_i\ne0$ 则 $s_q=0$。将 $\tanh[\beta(s_t+s_n)]$ 在邻和 $0,\pm2,\pm4$ 上分别代入，得到
$$
 \begin{split}
 \langle (S_p-S_{p-1})O\rangle
  ={}& (\operatorname{sech}(4\beta)-1)
        \sum_{i_n=p}\langle d_i s_t {\bf1}_{E_i}O\rangle\\
     &+\frac{2}{\tanh(2\beta)}
       \sum_{i\in\{y,z\}:i_n=p}
       \langle d_i\sigma_{\bar i}\operatorname{sech}^2(\beta H_i)\rangle .        \tag{2}
 \end{split}
$$
这里使用了 $2(\tanh4\beta-2\tanh2\beta)/\tanh2\beta=2(\operatorname{sech}(4\beta)-1)$。源外平层中 (2) 就是 (1) 的三自旋算符在原 Gibbs 律上的读数。穿源修正来自等时自旋的条件期望，沿用[穿源切口差](source-crossing-drift.md)的接触约定；完整四次、六次族本身在重合根上的系数仍由各自的局部恒等式决定。

在无限自由态可先按方形耗尽每个平层。两种重标恒等式的边界项取真空中心化后，每项至多 $O(L^{-2})$，由 Lebowitz 两个跨接配对与红外界可见，$O(L)$ 个边界位置的总费用趋零。真空部分在两端抵消。固定 $R,y,z$ 时，把切面移到两磁根上方距离 $a\to\infty$，短边折叠与两点格差界给 $\sum_x |\langle P_xO\rangle|\le C_{y,z}/a$。所以可从原切口向上望远镜求和 (2)，源内修正只出现一次。控制 $E_i$ 上的带符号占据不平衡到固定接触的精度，仍是整个半空间的缺口。

## 穿源项与原两点接触的符号和幅度

设上源为 $y$，并取 $C_y^0=\langle d_y\sigma_z\rangle
=G(y+q,z)-G(y-q,z)$。若 $C_y^0\ne0$，(2) 中穿源期望与它的比 $\rho_y$ 有如下不依赖 $R,y,z$ 的显式界。对 $k=0,1,2$，令 $b^{(k)}$ 恰有 $k$ 个分量为 $5\beta$，其余为 $-5\beta$，设
$$
 L(b)=\frac{\sum_{v\in\{-1,1\}^4} e^{b\cdot v}
                        \operatorname{sech}(\beta\sum_jv_j)}
              {\sum_{v\in\{-1,1\}^4} e^{b\cdot v}
                        \cosh(\beta\sum_jv_j)}.
$$
则在 $0<\beta<\infty$ 时
$$
 \operatorname{sech}^2(4\beta)<\min_k L(b^{(k)})\le\rho_y
                        \le\max_k L(b^{(k)})<1.                       \tag{3}
$$

沿过 $y$ 的格点 $q$ 镜折叠，以 $D=(\sigma-\sigma^\theta)/2$ 表示标记。$d_y=2D_{y+q}$，$\sigma_z$ 的偶部分由反射奇性消失。把 $z$ 换到正半空间后，其奇部分只引入一个总符号。对于有 $D_{y+q}$ 标记的配置，两枚 $q$ 邻居相反，所以两个穿源读数的比就是四枚镜上自旋 $v=(\sigma_{y\pm t},\sigma_{y\pm n})$ 的 $\operatorname{sech}^2(\beta\sum_jv_j)$ 均值。这个均值的权为正：固定折叠的 $D$ 顶点集与镜外偶自旋，求和奇自旋得到无场铁磁系统的两点函数乘配分函数。它与镜上自旋无关；零权样本可略去。因此分母为零时相应穿源读数也为零。

在此正权中再固定其余自旋，留下 $y$ 及这四枚镜上自旋。四枚之间无最近邻边；每枚除 $y$ 外最多五个单位耦合邻居，所以外场 $|b_j|\le5\beta$。中心的 $q$ 邻居互相抵消。对 $\sigma_y$ 求和使 $v$ 的条件权成为 $e^{b\cdot v}\cosh(\beta\sum v)$，给出恰好 $L(b)$ 的条件比值。固定另三个分量时，$L$ 对 $e^{2b_j}$ 是正分母的分式线性函数，极值可逐坐标取在端点。置换及同时翻号将十六个端点减至上述三个。每个端点均给予 $\sum v=0$ 与 $|\sum v|=4$ 正权，故两端严格。下源也满足同一估计。

由 (2) 从固定切口 $p_0$ 向上求和（仅越过 $y$），令 $c_y=-RC_y^0/(2G(y,z))$ 为原点对的切向平移接触，则
$$
 F(p_0)=(1-\operatorname{sech}(4\beta))\frac{R}{2G(y,z)}
             \sum_{p>p_0}\sum_{i_n=p}\langle d_i s_t{\bf1}_{E_i}O\rangle
          +\frac{2\rho_y}{\tanh(2\beta)}c_y .                         \tag{4}
$$
这里先取各平层再累加，和的存在由 (2) 的望远镜及远面衰减保证。已知固定的 Ward 系数仍按原磁权乘回 $F(p_0)$。式 (3) 在每个真实点对上给出穿源份额的符号和绝对幅度区间；(4) 中四邻同号事件的整半空间带符号和仍需按原系数匹配。
