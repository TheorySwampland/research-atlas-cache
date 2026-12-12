# 在两种磁荷上实现同一条保均值链

用[跳转稿 (1)–(5)](kernel.md)，令 $h=\eta\delta$，$s_j=jh$，下标 $j$ 代表在 $s_j$ 取值。下述 $p_j$ 是第二层的质量占比。把预定的两种质量写成 $(m_j(1-p_j),m_jp_j)$。本页处理确定的标量流。

## 预定演化

设 $m(0)$ 为正可和行向量，由一个光滑正密度在 $jh$ 取样乘常数得到。要求该密度前两阶导数相对自身有界，允许各 $h$ 使用不同的密度但界要一致。记
$$
 \begin{aligned}
 \Delta_j&=p_{j+1}-p_j,\qquad
     r_j^+=\frac{\nu_j}{\eta^2}\frac{\Delta_{j-1}}{\Delta_j+\Delta_{j-1}},
       \qquad r_j^-=\frac{\nu_j}{\eta^2}-r_j^+,\\
 L_h f(j)&=r_j^+(f_{j+1}-f_j)+r_j^-(f_{j-1}-f_j),\qquad
                  m(t)=m(0)e^{tL_h}.
 \end{aligned}                                                       \tag{1}
$$
$t$ 以单步为单位，尚未乘 $\delta^2$。跳率有正上下界，$L_h p=0$。该有界生成元的指数保持正性、总质量及 $p$ 一阶矩。下列估计对 $t\ge0$ 一致，
$$
       |(m(t)L_h)_j|\le Ch^2m_j(t),\qquad
               m_{j+1}(t)/m_j(t)=1+O(h).                            \tag{2}
$$
第一式在起点由差分得出。具体地，$r^++r^-=\nu/\eta^2$，$r^+-r^-=O(h)$ 连同其 $s$ 导数都为 $O(h)$，故对 $m\nu$ 取二阶差分及 $m(r^+-r^-)$ 取一阶差分都合用。再用指数的正性和交换性。由此还得 $m_j(t+u)/m_j(t)=1+O(h^2)$，$0\le u\le1$。

为证第二式，取可逆权
$$
            \pi_j=(\Delta_j+\Delta_{j-1})/
                               (\nu_j\Delta_j\Delta_{j-1}).
$$
它的相邻比为 $1+O(h)$，另有 $U=m/\pi>0$ 满足 $|L_h U|\le Ch^2 U$。令 $W_j=(U_j-U_{j-1})/h$。由 (1) 得
$$
         W_{j+1}= (1+O(h))W_j+O(h)U_j,\qquad
                 U_{j+1}=U_j+hW_{j+1}.
$$
两个方向一步的矩阵均为 $I+O(h)$，常数一致。故对 $|l-j|\le b/h$，$|W_l-W_j|\le C b(|W_j|+U_j)$，$0<b<1$。取足够小固定 $b$，若 $|W_j|\gg_b U_j$，朝 $U$ 递减的方向走 $\lfloor b/h\rfloor$ 步会变为负数。故 $|W_j|\le C U_j$，得 (2)。

## 跨界校正

令 $m=m(t),\,m'=m(t+1)$。给定两份暂定的行转移 $P^X_{lk},P^Y_{lk}$，行和均为一。记
$$
 P_{lk}=(1-p_l)P^X_{lk}+p_lP^Y_{lk},\qquad
                    D_{lk}=P^Y_{lk}-P^X_{lk}.
$$
允许把两者同加确定的行和零矩阵。先把 $P_{l,l+r}$ 调到 $P_r^*(s_l)$，保留 $D$。假设
$$
      D_{l,l+r}=\delta g_l\{K_r(s_l)+o(1)\tau^{|r|}\}               \tag{3}
$$
对全体指标一致。则只需再加相邻及对角上的 $o(1)$，就可精确做到
$$
       \sum_l m_l P_{lk}=m'_k,\qquad
                  \sum_l m_l p_l P^Y_{lk}=m'_k p_k.                \tag{4}
$$

证明时取截面 $j\mid j+1$，用 $\mathcal C_j A=\sum_{l,k}(\mathbf1_{k>j}-\mathbf1_{l>j}) A_{lk}$ 表示向右净流量。暂定总流及第二层流是
$$
        C_j=\mathcal C_j(m_lP_{lk}),\qquad
 C_j^Y=\mathcal C_j\big(m_l[p_lP_{lk}+p_l(1-p_l)D_{lk}]\big).
$$
有 $C_j=O(hm_j)$，由 (2) 及跳转均值为零。对第二层流减去 $p_j C_j$，得到
$$
 \frac{C_j^Y-p_j C_j}{m_j p'_j}
  =-\frac h2\sum_r r^2 P^*_r(s_j)
                   +\delta\sum_r r K_r(s_j)+o(\delta)
  =\frac{\delta\nu_j}{2\eta}+o(\delta).                             \tag{5}
$$
这里 $p'_j=p'(s_j)$。对位移 $r$ 跨截面的符号位置数为 $r$，各出发位置的 $l-j$ 带符号总和为 $-r(r-1)/2$。据此展开 $p_l-p_j$，一次矩由[跳转稿 (5)](kernel.md)消失。$\log m,\log p'$ 的逐步差为 $O(h)$，故跨距 $|r|$ 的相对变化至多 $Ch|r|e^{Ch|r|}$，可与几何尾一起求和。偏置项用了 $p_l(1-p_l)g_l=p'_l$。

目标总流 $C_j^\circ=\sum_{k>j}(m'_k-m_k)$ 是 $m_j(t+u)r_j^+-m_{j+1}(t+u)r_{j+1}^-$ 在 $0\le u\le1$ 的积分，亦为 $O(hm_j)$。目标第二层流 $C_j^{Y,\circ}=\sum_{k>j}p_k(m'_k-m_k)$，由 $L_hp=0$，满足
$$
   C_j^{Y,\circ}-p_j C_j^\circ
        =\int_0^1 m_j(t+u) r_j^+\Delta_j\,du
        =m_j p'_j\{\delta\nu_j/(2\eta)+O(\delta^2)\}.                \tag{6}
$$
分别把质量 $x_j,y_j$ 从 $j,j+1$ 的自环挪到对方，允许有符号，解
$$
 x_j-y_j=C_j^\circ-C_j,\qquad
       -\Delta_j y_j=C_j^{Y,\circ}-p_j C_j^\circ-(C_j^Y-p_j C_j).
                                                                    \tag{7}
$$
因 $\Delta_j=hp'_j(1+O(h))$，两笔都是 $o(m_j)$。各截面彼此独立，相邻截面的净流之差给逐点 (4)。

## 两侧共同偏差

后面需控制校正对入流均值的影响。对某个固定 $k$，若 $D$ 在附近比 (3) 还有如下估计，
$$
 \left|\frac{D_{l,l+r}}{\delta g_l}-\widetilde K_r\right|
       \le C(\delta+b_k)\,\tau_1^{|r|} A^{|l-k|+|l+r-k|},           \tag{8}
$$
其中 $A>1$，$0<\tau_1<1$，$\tau_1 A<1$，$\widetilde K$ 有一致几何界，且对 $j=k-1,k$ 使用同一列 $\widetilde K$，则
$$
              \left|\sum_l w_{lk}(l-k)\right|
                  \le C(\delta+b_k),\qquad
              w_{lk}=m_l P_{lk}/m'_k                               \tag{9}
$$
对最终的 $P$ 成立。确实跨这两个截面时 $|l-k|+|l+r-k|=|r|$，故 (5) 的偏置改用 $\delta\sum r\widetilde K_r$，误差为 $O(\delta(\delta+b_k))$。因此 $y_j/m_j$ 在这两处都等于
$$
         \eta^{-1}\Big(\sum_r r\widetilde K_r-\nu_k/\eta\Big)
                           +O(\delta+b_k).
$$
$x_j/m_j$ 与之差 $O(\delta)$。在入流均值中，$y_k$ 和 $x_{k-1}$ 的贡献相反，未校正的输入均值为 $O(h)$，故有 (9)。若只知 (3)，(9) 的右边一般只能换成 $o(1)$。
