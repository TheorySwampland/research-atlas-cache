# 对齐动量中心后的热源内积矩阵

Lacia，t16v。使用[两槽通量 (1)–(6)](wronskian.md)、本端[磁源动量窗 (1)–(3)][window]与[固定中心 (1)][time]及其候选前件。固定任意实际切线，以下常数可对切线一致取。作用在梯度闭像上的热流是 $F_T=e^{-T\mathcal T}\zeta$，$\mathcal T$ 是压缩位置平方。令 $a\to\infty$、$\theta=2\beta-1<1/2$，$t,u,x$ 在固定正紧段变化，
$$
   W_t(x)=W_X(xt/2,a/t)
         =e^{(a/t)P-a^2 x/(2t)} F_{xt/2},
       \qquad \mathcal G_{tu}(x)
             =\frac{\pi x}2\langle W_t(x),W_u(x)\rangle .
$$
$P$ 为第一水平轴的动量。对每个 $x$，表内各腿的动量中心都在 $ax$。下文按矩阵序比较不同 $x$ 处的内积，表内的半径 $a/t$ 可以不同。

## 结论

记 $\sigma_{tu}=(1/t+1/u)^{-1/2}$。任意有限表 $t_j$、复系数 $z_j$ 和 $x_1<x_2$ 都满足
$$
 \boxed{\quad
   \sum_{j,k}\overline z_j z_k\,\sigma_{t_jt_k}
          [\mathcal G_{t_jt_k}(x_2)-\mathcal G_{t_jt_k}(x_1)]
        \le C a^{\theta-1}(1+\log a)^3
                         \left(\sum_j|z_j|\right)^2 .
      \quad}                                                         \tag{1}
$$
按表的对角取单项就是[动量窗稿 (3)][window]的方向。非对角的权来自两个不同时长。消掉此权可在共用的 $x$ 窗上取平均。具体取固定非负 $\chi\in C_c^\infty((-1,1))$，积分一，
$$
             \mathcal G^\ell_{tu}(x)=
                       \int\chi(v)\mathcal G_{tu}(x+\ell v)\,dv .
$$
对 $a^{-1}\le\ell\le\ell_0$，$\ell_0$ 固定充分小，有
$$
 \boxed{\quad
  \sum_{j,k}\overline z_j z_k
          [\mathcal G^\ell_{t_jt_k}(x_2)-\mathcal G^\ell_{t_jt_k}(x_1)]
    \le C_\chi\big(a^{\theta-1}(1+\log a)^3
                       +a^{\theta-2}\ell^{-2}\big)
                                      \left(\sum_j|z_j|\right)^2 .
       \quad}                                                       \tag{2}
$$
例如可用 $\ell=a^{-1/2}$。这控制同一组不同热时间的任意复线性组合。没有假设各条热源波已收敛。

## 交叉高斯

沿用[两槽通量稿](wronskian.md)的 $g_r,G_{rs},G^a_{tu},B^a_{tu}$。这里 $r=a/t,\ s=a/u,\ p=|\mathbf P|$，故 $G^a_{tu}(x)=\langle g_r(ax),g_s(ax)\rangle$。记 $L=C_0\sqrt{1+\log a}$，$C_0$ 可取得足够大。则
$$
   \mathcal G_{tu}(x)
       =\frac{1}{\sqrt{2\pi}\sigma_{tu}}
           \int_{|y|\le L} e^{-y^2/(2\sigma_{tu}^2)}
               \frac{G^a_{tu}(x+y\sqrt x/a)}{t+u}\,dy
                       +O\big(a^{\theta-1}(1+\log a)^3\big).         \tag{3}
$$

确实以 $T=xt/2,\ U=xu/2$，$R=ax=2rT=2sU$。按[磁源动量窗 (1)][window]将两腿均换成对应的 $D U_r,D U_s$ 乘高斯窗。普通范数至多 $C a^{\theta/2}$，故内积误差在 (3) 范围内。两枚梯度波都来自水平径向源，标记空间旋转同时作用于两腿，故每个固定动量角处的内部配对等于其角平均。和[同稿 (5)][window]一样，角测度取 $d\varphi/(2\pi)$。令 $d=p(1-\cos\varphi)$，两腿的主项内积为
$$
   \frac{rs}{\pi\sqrt{TU}}\int_0^\infty
        p\,W_r(p)W_s(p)e^{(r+s)p}G_{rs}(p)
        \int_{-\pi}^\pi
         e^{-(r+s)d-(p-R-d)^2/(2x\sigma_{tu}^2)}
                                      \frac{d\varphi}{2\pi}\,dp .
$$
这里 $W_r(p)=\sqrt{2/\pi}K_0(rp)$ 仅在此式表示 Bessel 函数，没有热时间参数。可限 $|y|=|p-R|/\sqrt x\le L$、$|\sqrt{(r+s)p}\,\varphi|\le L$，误差至多 $O(a^{-3})$。例如对每个尾分别在两项平方上用[磁源动量窗稿][window]的远段估计，参数正紧时各档的固定倍数可由 $C_0$ 吸收。小动量端直接用 $D U_r,D U_s$ 普通范数及窗的指数衰减。

余下部分，
$$
   p\,W_r(p)W_s(p)e^{(r+s)p}
                  =(rs)^{-1/2}(1+O(a^{-2})).
$$
以 $\sqrt{(r+s)p}\,\varphi$ 为角变量，$d=O(L^2/a)$。取角高斯积分后得
$$
     \frac{e^{-y^2/(2\sigma_{tu}^2)}}{\sqrt{2\pi(r+s)R}}
                                (1+O(L^3/a)).
$$
将 $dp=\sqrt x\,dy$ 代入，再乘 $\pi x/2$，总系数是 $1/(\sqrt{2\pi}\sigma_{tu}(t+u))$。用 $|G_{rs}|\le C a^\theta$ 支付误差，得 (3)。

## 共用同一个位移变量

由[两槽通量 (6)](wronskian.md#同步放大和矩阵单调)，$G^a_{tu}/(t+u)$ 可以在 (3) 中换成 $B^a_{tu}$，只付 $C a^{\theta-1}$。这是用 $x$ 变量下的窗上确界 $C a$ 乘局部一次误差。于是
$$
 \sigma_{tu}\mathcal G_{tu}(x)
    = \frac1{\sqrt{2\pi}}\int_{|y|\le L}
       e^{-y^2/(2t)}e^{-y^2/(2u)}
                B^a_{tu}(x+y\sqrt x/a)\,dy
                  +O\big(a^{\theta-1}(1+\log a)^3\big).
$$
对固定 $y$，共同自变量 $x+y\sqrt x/a$ 随 $x$ 严格增加。窗中另两因子正好分到两腿。由 $B^a$ 按矩阵序非增，立即得到 (1)。

## 去掉时间权

把 $\chi_\ell(z)=\ell^{-1}\chi(z/\ell)$ 作为 $x$ 的共同测试。对任一固定 $y$，测试密度 $\chi_\ell(z-x)dz$ 在 $z\mapsto z+y\sqrt z/a$ 下的推前记为 $k_y(z)dz$。则
$$
      \left\|\tfrac12(k_y+k_{-y})-\chi_\ell(\,\cdot-x)\right\|_1
                     \le C_\chi \frac{y^2}{a^2\ell^2}
                                        \qquad (|y|\le L).
$$
事实上换元在公共正紧段有界可逆，以 $y/a$ 为参数，推前密度对参数的二阶导数的一次范数至多 $C_\chi\ell^{-2}$，用逆映射的三阶共同上盖与原密度的前两阶导数一次范数即可。取对称平均消去一次项。由 $B^a_{tu}=O(a^\theta)$ 和高斯二阶矩，(3) 在该测试下给出
$$
      \mathcal G^\ell_{tu}(x)=
           \int\chi(v) B^a_{tu}(x+\ell v)\,dv
          +O_\chi\big(a^{\theta-1}(1+\log a)^3
                             +a^{\theta-2}\ell^{-2}\big).
$$
右侧主项随 $x$ 按矩阵序非增，得到 (2)。对角阵的单调性本身不给这个结论。

**界限。** (2) 只能在 $x$ 的共同磨光后直接采用。若要在原参数点去掉 $\sigma_{tu}$，还需控制宽一的水平动量窗内的径向变化。本页不从下降性单独推出[位移差主项][diagonal]的数值上盖。已核对角平均的两端系数、矩阵权和变宽窗的方向，未通审源热流的原格恢复。

[window]: ../../shell/stationary/source-window.md
[time]: ../../shell/stationary/source-time.md
[diagonal]: ../../shell/stationary/source-diagonal.md
