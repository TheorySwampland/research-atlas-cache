# 正键的半格向量趋近同一真空，指定旋向后却能读出面迹的相位

ising-04，Lacia。接[固定虚角 (1)–(4)](rare.md)。采用[键镜交叉配对](twist.md)、[有号磁投影](../../20261211-tangent-uniqueness/higher/signed.md)、[面迹与时间转移](../../20261211-tangent-uniqueness/fk/single.md)及所引同题上游。全部辅助图都只在题定原格两半边各自加正键，原图仍为三维最近邻、单位耦合、精确临界、零场、无限体积自由态。下面给出一个不同于在单胞中形成偶背景的实现，允许两半的改动用同一组镜面站。包括两种情形。

* 每处只加一条固定强度的正键，按位置疏密指定已知的磁荷。指定旋向后的向量可以给面迹全部相位函数的 Gram 矩阵。
* 使用两种半径的正星，指定旋向后的向量把两条待比较切线的远磁荷读到同一份宏观面迹中。指定以前，各个归一向量却都在范数中接近共同真空。

## 半格试验

沿 $R\le S,\ R\to\infty$，取 $H=\lceil e^S\rceil$，$n=\lfloor\sqrt{\xi/c_H}\rfloor$，$N=n^2$，$D=H/n$，$\xi>0$ 固定。使用[平面稿](plane.md#在两半格分别加星)的左站 $x_i$、右站 $\Theta x_i$、平面位置 $p_i\in B=(0,1)^2$ 与 $Y_i=\sigma_{x_i}-\sigma_{\Theta x_i}$。预置每处的旋向 $\tau_i=\pm1$。两半用同一份 $\tau$。

一份布置 $a$ 在左边各站至多选一枚正窗 $A_{a,i}$，场窗中心在
$$
                  z_{a,i}=x_i-d_{a,i}e_1,\qquad d_{a,i}\ge D .
$$
$d_{a,i}$ 为整数。可按有限个高度分组，每组 $d_{a,i}/H\to h\ge0$。特别 $d=\lceil D\rceil$ 给 $h=0$。只选以下两种窗，或留空。

* 单站 $A_{a,i}=b\,\sigma_{z_{a,i}}$，固定 $b>0$。
* 半径 $L=R$ 或 $S$ 的一枚归一正窗 $Q_L(f)$，取固定有限组非负光滑紧支模板，中心放在 $z_{a,i}$，单位同[正星稿](dimer.md#几何)。每个边长 $S$ 个小方片的完整大块内，该类窗最多 $C c_L S^2$ 处。边条不上星。单站窗无须此限制。

令
$$
      C_{a,i}=\cosh(A_{a,i})/E\cosh A_{a,i},\qquad
      B_{a,i}=\sinh(A_{a,i})/E\cosh A_{a,i},\qquad
          q_{a,i}=\ell(B_{a,i}).
$$
空处取 $C=1,B=0$。单站窗有 $q=\tanh b$，正星有 $q=l_i/c_L$，见[正星稿 (4)](dimer.md#星心与邻站的首磁荷)。左半格改权
$$
       U_a=\prod_i(C_{a,i}+\sigma_{x_i}B_{a,i})
                   =\prod_i e^{\sigma_{x_i} A_{a,i}}/E\cosh A_{a,i}.
$$
给定另一份布置 $b'$，右半格改权为 $\Theta U_{b'}$。即使某处左右同时选星，两份远窗中心仍相隔至少 $2D$。没有新增跨镜键。

对每个高度组，设 $N^{-1}\sum_{i\text{ 在该组}}\tau_i q_{a,i}\delta_{p_i}$ 弱趋于 $g_{a,h}(p)d^2p$。每一组都可抽到这种极限，因为绝对质量在每个大块内散开后有统一密度上盖。设同时 $X_H\Rightarrow X$。定义
$$
       T_a=c_\beta a_0\xi\sum_h X_{-h}(g_{a,h}),\qquad
             a_0=1-G(e_1),\qquad c_\beta=\sqrt{e^{4\beta_c}-1}/2 .
$$
时间轴为第一轴，$X_t$ 是实际面迹，$\Theta T_{b'}$ 中的高度改用 $+h$。

## 结论

对任意固定有限份布置，包括全空表 $0$，
$$
 \boxed{\begin{aligned}
          E[U_a\,\Theta U_{b'}]&=1+O(e^{-\kappa S}),\\
      E\!\left[U_a\,\Theta U_{b'}\,
                         \prod_{i=1}^N (1+\mathrm i c_\beta\tau_iY_i)\right]
                    &\longrightarrow E_X e^{\mathrm i(T_a-\Theta T_{b'})}.
 \end{aligned}}                                                     \tag{1}
$$
旋向投影用全部 $N$ 个位置，包括两边都不加星的位置。常数可依固定布置与 $\xi$。在有限镜像自由盒中令 $u_a$ 为[键镜稿的左端点向量](twist.md#一条切缝)，用同一份真空范数归一，$U_a$ 的分母仍用原格单位。先作自由耗尽后 (1) 等价于
$$
 \begin{aligned}
              \|u_a-u_0\|^2&=O(e^{-\kappa S}),\\
       \langle 2^{N/2}\Pi_\tau u_a,\,
                    2^{N/2}\Pi_\tau u_{b'}\rangle
                   &\longrightarrow E_X e^{\mathrm i(T_a-\Theta T_{b'})}.
 \end{aligned}                                                      \tag{2}
$$
这里各式只涉及有限个矩阵元，有限盒可逐表取到所需精度。若所有高度极限为零，右侧为面迹上单位模相位的 Gram 矩阵，特别每个投影后向量的范数趋一。第一行没有周围真空的色散或频率截断。

## 分开投影镜面与远窗

为证明 (1)，在每对镜面站及每个远窗中心各取半宽 $cD$ 的互离盒，$c$ 固定充分小。给定所有盒外的自旋，条件独立。在本节以横线表示相应条件期望。写 $s=\sigma_{x_i},s'=\sigma_{\Theta x_i},g=g_D$。按[一格梯度 (2)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md#条件磁化的一格梯度)、[偶融合](../../20261211-tangent-uniqueness/fk/fusion.md)与普通磁投影有
$$
 \begin{aligned}
      |\bar s|+|\bar s'|&\le C g,\qquad
       |\overline{s-s'}|\le Cg/D,\qquad
       |\overline{ss'}-G(e_1)|\le Cg^2,\\
      |\overline C_{a,i}-1|&\le C S^{C'}g^2,\qquad
              |\overline B_{a,i}|\le C S^{C'}g .
 \end{aligned}
$$
远窗的未投影一次范数分别为一和至多一，支撑至多 $O(S)$。对单个位置，把两侧和该处旋向乘子一并求条件期望，记右边远窗的 $\overline B$ 为 $\overline B_{+,i}$，左边为 $\overline B_{-,i}$。由 $(s-s')s=1-ss'$、$(s-s')s'=-(1-ss')$，所得结果为
$$
          (1+\mathrm i c_\beta a_0\tau_i\overline B_{-,i})
          (1-\mathrm i c_\beta a_0\tau_i\overline B_{+,i})
                     +O\left(S^{C'}g^2+g/D\right).                  \tag{3}
$$
不加旋向乘子时则为 $1+O(S^{C'}g^2)$。上述两份纯虚增量因 $\overline B$ 为实值，乘子模都至多 $1+C S^{C'}g^2$。并且
$$
        N g_D^2\le C_\xi c_H^{1-b_*},\qquad
             N g_D/D\le C_\xi n^{1+b_*}/H ,
$$
$b_*<3/4$ 是滑动上幂。确实 $g_D\le Cg_H n^{b_*}$、$n^2 c_H\to\xi$。两份上盖都指数小。因此可在全部乘积中使用 (3)，总绝对误差为 $O(e^{-\kappa S})$。不带旋向即得 (1) 首行。带旋向时，再由条件独立将剩下乘积里的各个 $\overline B$ 换回原 $B$，外面取未改权原期望即可。

## 奇远窗的全阶求和

对出现的远窗子表按其真实三维距离取各处最近间隔 $H\rho_i$，上截 $H$，单处也取 $H$。所有 $\rho_i\ge c/n$。在每处取半宽 $c H\rho_i$ 的互离盒。按[有号投影 (2)](../../20261211-tangent-uniqueness/higher/signed.md)，可把各 $B_i$ 换成 $q_i\sigma_{z_i}$。若 $\Pi_i$ 表本次外投影，$m_i=(1+|q_i|)/N$，则
$$
 \begin{aligned}
          \|\Pi_i(B_i-q_i\sigma_{z_i})\|_\infty
                           &\le C e^{-\kappa S} N^{-1}\rho_i^{-b_*},\\
          \|\Pi_i B_i\|_\infty+
               \|\Pi_i(q_i\sigma_{z_i})\|_\infty
                           &\le C m_i \rho_i^{-b_*} .
 \end{aligned}                                                      \tag{4}
$$
因 $N c_H$ 有界、$|q_i|$ 最多增长固定多项式，且 $D$ 比窗宽大指数倍，故余项可吸收这些多项式。这里不能仅固定 $D$ 作为整张表的投影半径。

将 $m_i$ 按[稀疏稿的散布方法](rare.md#全阶上盖)移到平面坐标的大块，合成密度一致有界。左右可能有相同的平面中心，散布时分别用各自的连续质量独立积分。原三维间距至少 $c/n$，故对任一子表有 $\rho_i^{-b_*}\le C\widetilde\rho_i^{-b'}$，其中 $b_*<b'<1$，$\widetilde\rho_i$ 是散布后平面最近距离，上截一。于是
$$
       \sum_{|A|=k}\prod_{i\in A}m_i\rho_i^{-b_*}
                     \le C^k/(k!)^{1-b'/2}.                         \tag{5}
$$
核对平面版本。对独立均匀点取 $l=k^{-1/2}$ 和核 $\mathbf1_{0<r<l}(l/r)^{b'}$，每行一次与二次积分均至多 $C/k$，因为 $2b'<2$。按[最近距离图的展开 (5)](../../20261211-tangent-uniqueness/higher/sparse-gluing.md#最近邻距离乘积的求和)，每点至多一条出边，每个 $m$ 点连通分量的积分至多 $(C/k)^{m-1}$，先去叶，再在圈上用二次行和。标号分割的指数级数在 $z=c k$ 处至多 $e^{C'k}$，除回阶乘并乘 $l^{-kb'}$ 即得 (5)。这次用的是一份磁幂，故总和可积。

展开 (3) 后的乘积，(4)–(5) 给全部子表合计误差指数小。每个固定阶换成格站后按[稀疏稿的分离点矩传递](rare.md#每个固定系数)取极限，近对可用各自的 Wick 配对，平面散布后每一对只需 $2b'<2$。在平面分离的点，实际高度可有不同极限，连续模在三维正距离上仍成立。即使两处的高度都趋零，也由同一近对上盖处理。按 (5) 对全阶求和得 (1) 次行。所有符号只在相应一枚 $\tau_i$ 及左右两侧的反号处出现。

## 单条正键已经足够生成面相位

给定任意有限组有界连续面窗 $w_a$，先要求支在单位方片内。给每个大块内的位置对半分旋向，取同一个标号表供所有布置使用。选固定 $b>0$ 和充分大的固定 $\xi$，使
$$
                 \max_a\|w_a\|_\infty<
                                   \tfrac12 c_\beta a_0\xi\tanh b .
$$
每块中心读 $w_a$，在其符号对应的那一半中按占整块的份额 $|w_a|/(c_\beta a_0\xi\tanh b)$ 取整选点。所选处只加一条强度 $b$ 的正键，远站深度 $\lceil D\rceil$。此时 $T_a=X_\Sigma(w_a)$。对有限个预定高度也一样，先把各高度的所需份额加总后选择 $\xi$。扩大原片至任意固定有界方片只改变确定的平面密度因子。故可读出任意固定有限组面相位的 Gram 矩阵。面柱相位函数的线性张成在相应面律的二次空间稠密，由有限维 Fourier 唯一性及柱函数逼近即可。

## 同一旋向观察不同半径

全部 $\tau_i=1$，对一枚固定 $f$ 分别用左侧的 $R$ 或 $S$ 布置，份额照旧各为 $c_R,c_S$。两份布置的位置选择可任意重叠。两侧深度都取 $\lceil D\rceil$，极限为零。此时 (2) 的两向量差平方趋于
$$
                    2[1-\phi_X(\xi c_\beta a_0 d_f)] .
$$
如果改为深度分别趋于宏观 $h,k$，交叉项换为两张真实面之间延迟 $h+k$ 的配对。先取此极限，再使 $h+k\to\infty$，由面混合得到
$$
        \phi_X(\xi c_\beta a_0 L_{Z_1}(f))\,
        \phi_X(\xi c_\beta a_0 L_{Z_2}(f)).
$$
对充分弱的非零正窗，两枚磁荷均为正。若二者不等，可令较大的一枚刚刚越过正首根，较小的一枚仍在首根前，交叉项为负。这个选择用到[有限能量首根单纯性](../../20261211-c4-01-dilation-order/terminal/measure.md)。若 C 成立，则两半取相同高度时始终为非负的反射配对。

**范围。** 第一行的真空逼近在全表上指数小，但 $2^{N/2}$ 是更大的放大倍数。即使用单一固定强度、每处只添一条长键，指定旋向后也能产生任意有限组不同相位。因此不能以未投影向量接近来取消该倍数。要证明 C，仍须在相同模板和正确的两份归一化下控制投影后的差。
