# 远时双团比较能检出两插入中心的时间错位

沿用[第二次插入 (1)–(5)](reach-transition.md)、[两团未来分离 (1)–(5)](reach-future.md)的输入。设 $0<a<C$、$\epsilon>0$ 固定，$j$ 为大的尺度。选小固定 $s>0$，令
$$
       T_*=\frac{Cj}{s},\qquad
       a j\le N_i\le C j,\qquad
       s_i=N_i/T_*,\qquad i=1,2.
$$
两份空间纵轴为单位向量 $n_i$，横轴为转九十度的 $n_i^\perp$，$z_i=X_i n_i+Y_i n_i^\perp$。$t_i>0$ 且
$$
   N_i/2\le t_i\le (1+\kappa/2)T_*,
                        \qquad \big||Y_i|-N_i\big|\le1 .
 \tag{1}
$$
用[近三的中间谱窗](reach-transition.md) $D_i=\mathcal B(s_i,\kappa/2)$，各用自己的轴。$T_i$ 是输出处的 $F_{t_i}$ 平台，积分区域为中心在 $P_*=(4\sqrt2,0)$、半径 $2s_i^2$ 的球。取固定有界实磁奇面源 $A$，定义真实向量
$$
       C_i=e^{it_iH/2+i z_i\cdot\mathbf P/2}\,
                     T_i A_{z_i} e^{-it_i H} F_{N_i}(D_i) A\Omega .
$$
平移符号在本组稿中取 $U_{T,R}=e^{iT H+iR\cdot\mathbf P}$。存在充分小 $\kappa,s$，再取 $\varphi_0>0$ 充分小。若 $|n_1-n_2|\le\varphi_0$，则
$$
  \boxed{\begin{gathered}
             |T|+|t_1-t_2|\ge \epsilon j,\qquad
                  |R|\le (|T|+|t_1-t_2|)/100\\
       \Longrightarrow\quad
                  |\langle C_2,U_{T,R} C_1\rangle|\le C' e^{-c j}.
  \end{gathered}}
 \tag{2}
$$
这里没有给 $|T|$ 上限。$\kappa$ 固定后 $s$ 可再取更小，$\varphi_0$ 可随之缩小。两次的 $X_i$ 任意。事实上在
$$
             |X_i+t_i/\sqrt2|\le\beta s_i t_i,\qquad
                 \big||Y_i|-s_i t_i\big|\le\beta s_i t_i
 \tag{3}
$$
以外，$C_i$ 本身指数小。$\beta$ 可以在 $\kappa,s$ 以前指定足够小。

## 在独立空间保留两团的原始位置

由 (1) 得 $|Y_i|\ge(1-\kappa)s_i t_i$，且 $N_i/t_i$ 留在固定正紧段。将[第二次插入](reach-transition.md)的论证做到该文 (5) 后的最后一步。无接触部分、位置 (3) 失败部分都已在未投影前指数小。在 (3) 内，两个中心
$$
                    Z_{+,i}=z_i,\qquad
                  Z_{-,i}=-t_i n_i/\sqrt2
$$
符合[未来分离](reach-future.md)的几何。到指数小误差，未作中心移位的向量是两份独立输入在出射表示中的合并，独立输入为
$$
        (D_{+,i}\otimes D_{-,i}) f_i .
 \tag{4}
$$
这里 $f_i$ 有共同范数上盖，两份都是非空、偶，占用各在 $Z_{\pm,i}$ 半径 $4\beta s_i t_i$ 内。$D_{\pm,i}=\chi_{\pm,i}(\mathbf Z) F_{t_i}(B_{\pm,i})$ 是[未来分离中 (2) 之前的紧谱乘子](reach-future.md#单团的全时间估计)，靠近 $(2\sqrt2,\pm2 n_i)$。这两个谱邻域都可事先取任意足够小，再选 $\beta,\kappa,s$。

为核实这里的合并，按[全时间比较 (5)](reach-future.md)，远时极限与初时向量之差已有范数指数上盖。远时极限是先在 (4) 的两份上分别用 $W_+^*$ 读为双最低粒子，再将两个速度区的粒子合为四枚，最后用 $W_+$。在两个速度区互离时这是有序两团张量空间上的等距映射，交织全部真实平移，由[有序速度片 (1)](atom-fock.md)和[实际交织 (5)](atom-local.md)。$n_i$ 够近时可对两份使用相同的正、负速度开区，故比较内积时合并映射完全消去。所有替换误差在任意实平移下仍是指数小。各 $s_i$ 在固定正紧段，以上局部化估计一致。若需逐轴选编码，可在同一编码用[位置记录](reach.md)的紧性论证对收敛的轴取极限。实际场的旋转不变性也允许从任一固定方向得到同样的谱邻域大小。

## 只需独立空间的粗速度

令
$$
            d_t=t_1-t_2,\quad T'=T+d_t/2,\quad
            R'=R+(z_1-z_2)/2,\quad M=j+|T'| .
$$
在两份独立空间，配对的平移分别都是 $U_{T',R'}$。给定任意小的 $\eta>0$，将上面的谱邻域和 $\beta$ 取得足够小。则除指数小误差外，非零配对必须同时满足
$$
          |Z_{\pm,1}-Z_{\pm,2}-R'-v_\pm T'|\le\eta M ,
                      \qquad v_\pm=\pm n_1/\sqrt2 .
 \tag{5}
$$
精确含义是任一式失败时配对指数小。从 $f_i$ 所给的硬位置限制开始，在每份上需比较的算子是
$D_{\pm,2}^* D_{\pm,1} U_{T',R'}$
在相应两位置窗之间的压缩。给乘子在尺度 $2M$ 附上一枚稍大的高斯平台，再附另一枚更大的平台，误差 $Ce^{-c M}$。取两枚紧谱乘子的实 Fourier 展开，按[全时尾 (3)](reach-future.md)，移位大于任意固定小倍 $M$ 的部分至多 $Ce^{-c j}$，因 $t_i$ 与 $j$ 在固定倍内。小移位同较小平台合看，按[小跳 (2)](exponential-window.md)只多吃任意预定的小比例位置余量，误差 $Ce^{-c M}$。大空间平移 $-R'$ 可取整胞部分直接平移，余下有界部分并入小移位。对较大平台用[偶态传播 (4)](reach-speed.md)，时刻 $-T'/(2M)$。负时可用实面表示的共轭，动量也变号，故同一速度式。初始位置半径不超过 $8 C\beta j$，可先选 $\beta$ 使其符合该传播估计。于是 (5) 失败时至少一个张量因子在压缩后指数小，任意纠缠态都受此界。

## 两个中心给出两条不同的等式

沿 $n_1$ 读纵向分量，记 $R_x=R\cdot n_1$。在 (3) 时，
$$
        (z_1-z_2)\cdot n_1,\quad
                  (Z_{-,1}-Z_{-,2})\cdot n_1
                      =-d_t/\sqrt2+O(C\beta j+\varphi_0 T_*) ,
$$
即两个数各有这一展开。由 (5) 得
$$
    |T/\sqrt2-R_x|,\qquad |(T+d_t)/\sqrt2+R_x|
          \ \le\ \eta(j+|T|+|d_t|)+C'(\beta j+\varphi_0 T_*) .
 \tag{6}
$$
第一项来自没有被插入的旁观组，$d_t$ 在此抵消。第二项来自目标组。令 $D=|T|+|d_t|$，则 $D\le2|T|+|T+d_t|$。先取 $\eta$ 小于固定小倍 $\min(1,\epsilon)$，再取 $\beta$、$\kappa$、$s$、$\varphi_0$ 使最后两项也小于 $D/100$，(6) 与 (2) 前提不相容。以上证明对失败位置上界及成功位置上界都有固定的正指数。
