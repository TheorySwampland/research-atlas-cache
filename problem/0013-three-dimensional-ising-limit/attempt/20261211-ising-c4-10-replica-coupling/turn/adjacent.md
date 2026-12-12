# 三个正方向和一个相邻格差

ising-max-10，Lacia。采用[剪切谱表](tilt.md#精确导数)（15c44f35）、[基本方格极限](face.md)（c8bc4c21）、[整格方向](tail.md)（bfcecb9c）及其候选前提。另用 t16w [质量谱 (4)–(6)](../../20261211-conformal-locality/choice/comparison/mass.md)（Git blob 126e1edc）与[单距离](../../20261211-conformal-locality/stress/trace.md)（f2a203cd）、[原格剪切反射](../../20261207-stress-ward-astra-pro/work/shear-spectral-bound.md#从三个转移方向得到整格界)（af9daef8）。本页将[整行消元](row.md)改到固定个格相关上。两页均不依赖非固定端点平衡。

## 格点

题定三维最近邻、单位耦合、精确临界、零场无限体积自由态。以基本方格 $d=\sigma_0\sigma_{e_1+e_2}-\sigma_{e_1}\sigma_{e_2}$ 定义
$$
    C(z)=E[d\,\tau_z d],\qquad
    t_R=C(R e_3),\qquad v_R=-C(R e_2),\qquad
    w_R=C(\lfloor R/\sqrt2\rfloor(e_1+e_2)).
$$
这三个量分别非负，前两项由法向转移的对称、反对称插入；第三项关于垂直于面对角线并交换两端的格镜为偶，镜内点只互换或固定，故由反射正性。记
$$
              Z_R=3R(v_R-v_{R+1})-9v_R-5t_R-4w_R .
$$
有
$$
 \boxed{\qquad
       \liminf_{R\to\infty}\frac{Z_R}{t_R}\ge0,\qquad
       \text{完整 Comparator C}
            \quad\Longleftrightarrow\quad
       \limsup_{R\to\infty}\frac{Z_R}{t_R}\le0.
       \qquad}                                                      \tag{1}
$$
更强地，沿任何一枚实际切线 $X$ 的实现整数列有
$$
   \boxed{\quad
        \lim_R\frac{Z_R}{t_R}=
           \frac{1}{8\pi\, t_X(1)}
              \int m^2 e^{-m}(3+3m+m^2)\,d\rho_{0,X}(m).
        \quad}                                                      \tag{2}
$$
右侧在**每枚**非固定切线上严格正。缺 (1) 的反向上盖。三种读数的比例、差分中的格距和 $t_R$ 的规范都固定，不需要知道磁量纲。

## 三种极化

连续量记 $t(r),v(r)$ 如倾斜稿，$w(r)$ 为沿 $(e_1+e_2)/\sqrt2$ 分离距离 $r$ 的同一 $12$ 配对。先把分离轴转到 $e_3$，定义
$$
           u(r)=\tfrac13\langle S(0)S(re_3)\rangle,\qquad
                    S=T_{33}-(T_{11}+T_{22})/2 .
$$
转动给 $4w=3u+t$，因对角处原分量变为 $(T_{33}-T_{11})/2$，$S$ 与 $T_{22}-T_{11}$ 的交叉为零，且后者自配对为 $4t$。

令 $D=r\partial_r,\ k=D-2$，
$$
       g_i(r)=\frac r{4\pi}\int e^{-mr}d\rho_i(m),\qquad
       P_i=k(k-2)g_i,\qquad i=0,2 .
$$
下表左边乘了 $r^6$，右边两列是作用于相应函数的多项式，
$$
 \begin{array}{c|cc}
     &P_2&P_0/4\\\hline
      r^6t& k(k-2)-2 & 1\\
      r^6v&-2(k-1)&3-k\\
      r^6u&6 &[(k-3)^2+2]/3 .
 \end{array}                                                       \tag{3}
$$
前两行见倾斜稿。为核第三行，用 $\mathcal L_{ij}=\partial_{ij}-\delta_{ij}\Delta$，$\Delta_\perp=\partial_{11}+\partial_{22}$。无迹横向的自旋二乘子同度规收缩即为零，故其上 $S$ 可换成 $3T_{33}/2$，两端及 $1/3$ 系数给 $3\Delta_\perp^2/4$。在径向 $r^p$ 上，轴处 $\Delta_\perp^2$ 给 $8p(p-2)r^{p-4}$。迹谱上 $S$ 收缩给 $\partial_{33}-\Delta_\perp/2$。两端平方后对同一径向幂给 $p(p-2)((p-3)^2+2)r^{p-4}$。换 $r^2$ 倍径向函数记号后 $p$ 表 $k$，得表。

因此
$$
 \begin{aligned}
   r^6[-3(D+3)v-5t-4w]
       &=\tfrac12(k+1)(k-4)P_0\\
       &=\tfrac12(1-D)(2-D)(4-D)(6-D)g_0 .
 \end{aligned}
$$
在 $r e^{-mr}$ 上，前两因子先给乘子 $(mr)^2$，接后两因子给 $(mr)^2(3+3mr+(mr)^2)$。故
$$
    -3(D+3)v(r)-5t(r)-4w(r)
      =\frac1{8\pi r^3}\int m^2e^{-mr}(3+3mr+(mr)^2)d\rho_0(m).
                                                                    \tag{4}
$$
右侧关于 $r$ 完全单调，因三项展开均为正 Laplace 变换；固定时恒零，非固定时由迹谱及无零质量原子得严格正。

## 传回

沿实现列，固定任一 $s>0$，$t_{\lfloor sR\rfloor},v_{\lfloor sR\rfloor},w_{\lfloor sR\rfloor}$ 同除 $t_R$，分别趋于 $t(s),v(s),w(s)$ 除以 $t(1)$。这是[单格比证明](unit.md#解限)取相应分离方向，末端两立方选成足够小的不交比例即可。$v_R$ 在 $R\ge1$ 为正压缩的矩列，故非增凸。相邻差商被向前向后固定比例的割线夹住，送比例到零即得 $R(v_R-v_{R+1})/t_R\to-v'(1)/t(1)$。代 (4) 得 (2)。也可仅用 $v_R-v_{R+1}$ 的反射矩表示，不对未知的慢变因子微分。

所有切线固定后接 07 选择，按[单格比末段](unit.md#解限)恢复完整 Comparator C 所有量词，包括正实全格距、同一高斯窗真实方差的确定归一、同一非零场律及全部混合矩、其它确定正归一任一非零弱子列的正倍数分类。本页未证明原格为何达到该界。
