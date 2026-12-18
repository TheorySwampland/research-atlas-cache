# 两种剪切都读出同一个磁斜率

取[最近邻剪切 (1)–(5)](stretch.md)、[局部接触 (1)–(5)](contact-field.md)、[磁压截距 (2)–(3)](intercept.md)和[空间矩 (1)–(3)](weighted.md)及其前件。记 $h=s/T_R$，$t=\log R,\ b_t=3-\lambda(t)$。$U(h)$ 读一份弯曲的场，$V(h)$ 读两份线性场，反映同一枚 $J=B_{11}-B_{22}$ 的一阶和二阶响应。$Z(h)$ 是磁协方差的二阶空间矩。定义
$$
        b_U=-\frac{2U}{h Z},\qquad b_V=\frac{2V}{Z}-1,\qquad
        X(h)=\int_0^h\sqrt{Z(y)}\,dy,\qquad b_X=\frac{X}{2h\sqrt Z}.
$$

## 比直接收敛快一个对数

在每个固定正紧段 $s\in I$，任意固定 $k$ 阶 $s$ 导数在内，
$$
 \boxed{\displaystyle
        b_U=b_t+O(w(t)),\qquad b_V=b_t+O(w(t)),\qquad
                        b_X=b_t+O(w(t)),\qquad w(t)=t^{-1-\kappa}.}    \tag{1}
$$
快支仍可用任意固定负幂。特别 $-U,V$ 对充分小的正场严格正。两式中的定标常数 $l_D$ 一样。只用真实的 $P_1-P_2$ 而不预知其定标时，仍有
$$
 \boxed{\displaystyle
      \frac{h V(h)}{-U(h)}
           =1+\frac1{b_t}+O(w(t)).}                                  \tag{2}
$$
这比只知比值趋于 $1+1/(3-\Delta)$ 多一项可和的误差控制。

## 三次速度

先证对固定 $R$ 微分 $s$ 时，有
$$
         \frac R{T_R}\big(2U(s/T_R)+b_t (s/T_R) Z(s/T_R)\big)
                                       =O_{I,k}(w(t))\quad\text{于 }C^k(I).
                                                                         \tag{3}
$$
复用[仿射检验 (4)](stretch.md)的 $D=LR$、质量一窗 $w_0$，在半径二内为一的截断 $\chi$。把[实源 Ward (1)][ward]中的迹换成[局部接触稿](contact-field.md)的 $\Theta^{[m]}$，$D_m\asymp R/400$，只付 $O(L^3 R^{-\tau})$。速度用
$$
                v(a,d)= e_1\chi(a)(a_1-d_1)^3/3 .
$$
按 $d_1$ 展开，每一项为只依赖 $a$ 的速度，配对 $w_0(d)$ 乘相应的 $d_1$ 次幂作一次源导数。求和后，速度梯度在第一槽 $a=z/D$，磁源在第二槽 $d=y/D$。显式源因子的微分给
$$
              m(h)\sum_y
                  \left.\operatorname{div}_d(w_0(d)v(a,d))
                                                       \right|_{a=d}
$$
乘 $1/T_R$，其值为零。这里无论同时移动两槽或先分别求导，到对角都因三次零而消失。常源的散度项将应力补成 $B+I(\Theta^{[m]}+3h\sigma)/3$。于是
$$
  \begin{split}
  \frac1{T_R}\sum_{z,y}w_0(y/D)D_a v(z/D,y/D):
       \operatorname{Cov}_h\left(B(z)+\tfrac13 I
          (\Theta^{[m]}(z)+3h\sigma_z),\sigma_y\right)
                  =O_{I,k}(L^{C_k}R^{-\epsilon_k})\quad\text{于 }C^k(I).
  \end{split}                                                          \tag{4}
$$
说明这里取任意固定阶导数的意义。先使均匀源参数的变动只在半径 $6D$ 内有公共平顶，外加一倍光滑过渡，包含全部速度及一次磁测试。对 [Ward 式][ward] 作一次测试导数和至多 $k$ 次平顶导数，步长取 $R$ 的足够小负幂。未微分等式有严格余幂，多一阶导数由[剪切稿 (4) 后](stretch.md)的内盒复分子和外胞实矩证明给 $L^{C_k}$。其中 $\Theta^{[m]}$ 使用同一内盒估计。求导后将平顶补成全格，截断应力是半径小于 $R$ 的有界局部函数，任一新增尾项在联合累积量中有宽度可比最大距离的空正场环带，故总费用是 $R$ 的多项式乘 $e^{-c_k L}$，$L=R^\delta$，$\delta>0$ 可按 $k$ 取小。对 $\chi$ 的补齐相同。

补齐后只有 $11$ 分量，乘 $((z_1-y_1)/D)^2$。用平移不变性和 $\sum_y w_0(y/D)=D^3+O_N(D^{-N})$。扣去[局部接触 (5)](contact-field.md)的插入 $\Theta^{[m]}+\lambda h\sigma$，误差至多 $C_{I,k} Lw(t)$，因二次窗在锚点为零。剩下的式子除以 $L$ 给
$$
   \frac R{T_R}\sum_x x_1^2
        \operatorname{Cov}_h\left(B_{11}(0)+b_t h\sigma_0/3,\sigma_x\right)
                                                =O_{I,k}(w(t)).
$$
由无迹和坐标交换，和式为 $4U/3+2 b_t h Z/3$，证明 (3)。

## 对 $s$ 微分

由[空间矩 (2)–(3)](weighted.md)，$R Z(s/T_R)/T_R^2$ 在 $C^k(I)$ 有界且有正下界，并且
$$
       h\partial_h\log Z(h)=1/b_t-2+O_{I,k}(w(t)).
$$
使用 $H(t+v)=s/T_R$，这里 $v$ 及各固定阶 $s$ 导数有界，$b_{t+v}-b_t=O_{I,k}(w(t))$。由 (3) 得 (1) 第一式，微分后
$$
                  U'/Z=(b_t-1)/2+O_{I,k}(w(t)).
$$
[剪切稿 (1)](stretch.md)的 $V-U'=Z(1+O(R^{-\epsilon}))$ 允许固定阶 $s$ 导数，沿 (4) 的平顶和高差方法对该稿 (4) 多微分这些次数即可。故有 (1) 第二式。

对第三式，先取 $h=H(t)$，写
$$
        X(H(t))=\int_t^\infty b_u H(u)\sqrt{Z(H(u))}\,du .
$$
被积项为 $b_u e^{-u/2}$ 乘[空间矩 (3)](weighted.md)的 $e^{V(u)/2}$，后两份缓变系数的导数都有 $O(w(u))$ 上盖。一次分部积分给 $b_X=b_t+O(w(t))$，其导数用原式及上式求出，同一紧段内仍成立。它还证明 $X$ 确实在零端可积。按[截距稿](intercept.md)的插值约定，整数格和连续 $R$ 之间的指数小误差不影响结论。

## 两个不需指数的用法

令 $b_{\rm obs}(h)=(h V/(-U)-1)^{-1}$。对 $h=H(t)$ 由 (1)–(2) 有
$$
 \begin{split}
       \lim_{h\downarrow0} h\,\mathfrak p(h)^{-b_{\rm obs}(h)/3}
                                        &=P^{-1/\alpha} A^{-1},\\
       \int_{t_0}^t (b_{\rm obs}(H(u))-(3-\Delta))\,du
                          &=\log(e^{\Delta t}g(e^t))+C+o(1).         \tag{5}
 \end{split}
$$
第一行用[截距 (1)、(3)](intercept.md)，$O(w(t))|\log\mathfrak p(h)|=o(1)$。第二行用 $b_t-(3-\Delta)=\partial_t\log(e^{\Delta t}g(e^t))$，只需对误差绝对积分。还可用场代替时间。取 $\xi(h)=\sqrt{Z(h)/m'(h)}$ 为二阶矩长度。由 (1)、[空间矩 (3)](weighted.md)和[截距 (2)–(3)](intercept.md)，
$$
      (h\partial_h)\log\xi(h)=-1/b_{\rm obs}(h)+O(w(t)),\qquad
       \lim_{h\downarrow0} h\,\xi(h)^{b_{\rm obs}(h)}
            =\left[\frac{Z_*}{\alpha(\alpha-1)P}\right]^{b/2} A^{-1}.
$$
确实 $\xi(H(t))e^{-t}\to[Z_*/(\alpha(\alpha-1)P)]^{1/2}$，其对数导数为 $O(w(t))$。故对数截距仍使用[截距 (4)](intercept.md)的 $-a(t)+t a'(t)$。这些量允许磁振幅为零或正无穷。以上只控制了 $b_{\rm obs}-b_t$，尚缺 $b_t-b$ 的积分。

[ward]: ../../20261212-ising-trace-ward/background.md
