# 短磁对倾角的两个相反严格符号

Lacia，`ising-trace`。采用[共同选择 (1)–(4)](gap.md)、[双磁系数 (1)–(3)](shear.md)、`t16w` [系数定号 (1)][negative]、[分离核 (1)][kernel]、[偶融合 (2)](extremum.md)及其候选上游。这里的倾角是在**磁对中心与长度不变**时改变两根的朝向，读数只用应力与双磁根的三点。标量扇区可以比三次大得多，故只有选好的差用三次定标。

## 几何与结论

在实际切线 $X$ 上固定标准正交三标架 $n,b,t$。$0<h<1/4$，$-1<u<1$，令
$$
    v=\sqrt{1-u^2},\quad e=u n+v b,\qquad
    y=n+h e/2,\quad z=n-h e/2,\quad s=|y|,\quad l=|z| .
$$
取[三个严格系数 (1)](strict.md)并将整式除以 $K_X(h)$，本页记为
$$
     \mathcal T=\frac{\langle T(0) X(y) X(z)\rangle}{K_X(h)}
              =d I-a_1 yy^{\mathsf T}-a_2 zz^{\mathsf T}
                                      +a_{12}(yz^{\mathsf T}+zy^{\mathsf T}).
$$
记
$$
    L_h(u)=\log\frac{a_1 s^4}{a_2 l^4},\qquad
    F_h(u)=\frac{a_1 s^4+a_2 l^4-2a_{12}s^2 l^2}{(1+h^2/4)^2}.
$$
$L_h$ 奇，$F_h$ 偶。写 $U=Q_0,P=-Q_1,V=Q_2$ 为这条切线的单位距读数，$c_h=c(X_{[h]})<0$。

对全部实际切线以及 $0\le u^2\le1$，有一致余幂
$$
 \boxed{\begin{aligned}
       \partial_u L_h(u)
           &=2h(1-P/V)+O(h^{1+\epsilon}),\\
       \partial_{u^2} F_h(u)
           &=-\tfrac12 c_h h^3
                     \big(\tfrac32U-2P+\tfrac12 V\big)+O(h^{3+\epsilon}).
 \end{aligned}}                                                       \tag{1}
$$
共线端取光滑延拓，第二式用 $u^2$ 为变量。若完整 C 失败，则有**一条实际切线、两个常数 $\eta,h_0>0$**，对所有 $0<h<h_0$ 和全部角度同时满足
$$
    \boxed{\qquad
           \partial_u L_h(u)\le-\eta h,\qquad
           \partial_{u^2} F_h(u)\ge\eta h^3 .
      \qquad}                                                         \tag{2}
$$
这直接由[共同选择 (4)](gap.md)及 $-c_h$ 有统一正下界。因而若例如每一条切线都存在任意短的 $h$，使某个 $u>0$ 满足 $a_1 s^4\ge a_2 l^4$，就够完整 C。也可换成某个 $u>0$ 满足 $F_h(u)\le F_h(0)$。可允许 $h,u$ 都依赖切线。两个反向比较任一尚未证明。注意 $F_h\ge0$ 逐点不等同于第二种反向比较。

## 取差后再用短对展开

对正交的方向 $e,e'$，[双磁系数 (2)](shear.md)将两枚归一化双磁对之差替换为
$$
                \tfrac12 c_h h^3(T_{ee}-T_{e'e'})(n)
$$
加外预测 $O(h^{3+\delta})$ 的余项。任意两方向先通过共同正交方向相减，保持同一上盖。将第二方向取球面平均，得
$$
 \mathcal T_{ij}(e)=S_{ij}(n;h)
   +\tfrac12 c_h h^3
         \langle T_{ij}(0)T^0_{ee}(n)\rangle
   +O(h^{3+\delta}).
                                                                    \tag{3}
$$
$S$ 是左侧对方向平均，故在 $b,t$ 平面内各向同性。归一化磁对先各换半径 $h/16$ 壳，得到有界偶读数，按[偶融合 (2)](extremum.md)与一端的中心化应力配对得
$$
                       |S|\le C h^{2\alpha+\delta'}
                            \le C h^{1+\delta''}
$$
其中 $\alpha>1/2$。这里没有假设标量以三次衰减。

给出 (3) 带角导数和端点的精度。共同旋转后保持磁对方向不变，只移动应力，及在外面转动指标。两份归一化有界壳代表的差和应力代表都可固定在同一小球内，余项先投到固定大于该球、远小于观测距离的一圈。由双磁系数稿，该投影用上确界计已经有 $O(h^{3+\delta})$。按[分离核][kernel]中有隙两份局部函数的解析平移估计，移动应力有任意固定阶导数的同一上盖。对固定方向与球平均的差可先按方向差代换，再积分。因而 (3) 的误差在任意固定阶球面导数下仍有同一上盖。

记 $M=\mathcal T_{nb}$，$N=\mathcal T_{bb}-\mathcal T_{tt}$，$R=\mathcal T_{nn}-\mathcal T_{tt}$。由[轴向三投影](axis.md)，
$$
 \begin{aligned}
      M&=\tfrac12 c_h h^3 Q_1 u v+O(h^{3+\delta})\,v,\\
      N&=\tfrac12 c_h h^3 Q_2 v^2+O(h^{3+\delta})\,v^2,\\
      R&=S_{nn}-S_{tt}
             +\tfrac12 c_h h^3\left[Q_0(3u^2-1)/2+Q_2 v^2/2\right]
                                    +O(h^{3+\delta}) .
 \end{aligned}                                                       \tag{4}
$$
误差系数是 $u$ 的光滑函数，各固定阶仍有同样的余幂。事实上在共线端用 $v$ 为局部坐标，$M$ 关于 $v$ 奇，$N$ 偶且原点为零。除去所列因子后是光滑偶函数，换成 $v^2$ 只需有限个更高阶导数的界。$u=0$ 处同理可将偶函数换成 $u^2$。由三投影，$R$ 中平均项的系数与角度无关，故任意大小的该项都在角差中消失。

## 四次比的斜率

令 $p=hv/2,\ d_*=hu/2$ 以及
$$
       A=a_1+a_2+2a_{12},\qquad B=a_1-a_2,\qquad C=a_1+a_2-2a_{12} .
$$
代入分解有精确关系
$$
             N=-p^2 A,\qquad M=-p(B+d_* A),\qquad
                         R=-C-2d_*B-d_*^2 A .
$$
结合 (4)，
$$
   A=-2 c_h h V+O(h^{1+\delta}),\qquad
   B/A=\tfrac12 h u(Q_1/Q_2-1)+O(h^{1+\delta}),\qquad
   C/A=O(h^{\epsilon}) .
$$
均可取一阶 $u$ 导数。特别 $a_1,a_2,a_{12}$ 都为 $A/4$ 加 $o(h)$。因此
$$
   \log(a_1/a_2)=\log\frac{A+C+2B}{A+C-2B}
            =2h u(Q_1/Q_2-1)+O(h^{1+\epsilon}) .
$$
再加 $4\log(s/l)=4hu+O(h^3)$ 得 (1) 首行。

## 同一三点上的横向差

取 $\lambda=(1-h^2/4)/(1+h^2/4)$，$w=n+\lambda(u/v)b$。有 $w\cdot y=s^2/(1+h^2/4)$，$w\cdot z=l^2/(1+h^2/4)$，因此
$$
     -F_h(u)=\mathcal T_{ww}-|w|^2\mathcal T_{tt}
                     =R+2\lambda(u/v) M+\lambda^2(u^2/v^2)N .
$$
按 (4) 消掉 $v$ 的分母，$\lambda$ 在三次项中可换为一。对 $u^2$ 求导后，$S$ 消失，三项系数相加即给 (1) 末行。这一步只用各向异性的三次展开。

[negative]: ../20261211-conformal-locality/escape/far/seven.md
[kernel]: ../20261211-conformal-locality/stress/kernel.md
