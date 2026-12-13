# 在指数收缩的能量区间上逐角动量确定四粒子产生概率

**条件证明候选。** 采用[逐个角动量 (1)–(5)](production-each.md)、[长平移的单角上盖 (1)](time-wave.md)和[局部交叉密度 (1)–(5)](cross-density.md)的全部前提。仍是同一条欧氏不变临界磁切线的同列严格升温零场。$w=E_{\rm cm}^2/(4m^2)$，$P_{4,j}$ 是两枚最低粒子在角动量 $j$ 产生四枚最低粒子的实际概率。令
$$
     b(w)=\operatorname{arcosh}\left(1+\frac{2w}{(w-1)(w-4)}\right),
             \qquad C_4(w)=\frac{4\pi^2(w-4)^2}w .
$$
在八旁的一枚开邻域 $J_0$，对所有正偶 $j$、所有子区间 $V\subset J_0$，存在 $c>0$ 使
$$
 \boxed{\begin{aligned}
   \left|\int_V e^{jb(w)}
               \left(P_{4,j}(w)-\frac{2}{\sqrt w}I_j^0(w)\right)\,dw\right|
                            &\le C e^{-cj},\\
   j^2\log^4 j\int_V e^{jb(w)}P_{4,j}(w)\,dw
                    &=\int_V C_4(w)\,dw+o(1)|V|+O(e^{-c j/2}).
 \end{aligned}}
 \tag{1}
$$
所有余量对区间位置和长度一致。$I_j^0$ 是仅用阈值吸收数据的[比较系数 (4)](cross-density.md)。第一式即给比较主项的指数精度，绝对值仍在积分外。第二式在 $|V|\ge e^{-cj/4}$ 上有一致的相对渐近。指定[四体动量偏差](production-shape.md)小于任意固定容差时也成立，$J_0,c$ 可相应变小。

尤其给定 $L>0$，中心 $w_j\to w_0\in J_0$，则
$$
 \boxed{\quad
    j^3\log^4 j\,e^{j b(w_j)}
       \int_{|w-w_j|\le L/j}P_{4,j}(w)\,dw
             \ \longrightarrow\
               C_4(w_0)\int_{-L}^{L}e^{-b'(w_0)u}\,du .
          \quad}
 \tag{2}
$$
这里 $j$ 沿**全部**正偶整数，$L$ 可任意小。更窄的窗 $V_j$ 若以 $w_j$ 为中心且 $e^{-cj/4}\le |V_j|=o(1/j)$，则
$$
           \frac{j^2\log^4 j\,e^{j b(w_j)}}{|V_j|}
                         \int_{V_j}P_{4,j}
                    \ \longrightarrow\ C_4(w_0).
 \tag{3}
$$
不在固定 $j$ 令能量窗任意缩小来推断逐点值。

## 对比较函数也有高频增益

固定[低频误差 (1)](cross-fourier.md)的高斯系数 $A$ 和正频率比例 $\epsilon$，选用[高频估计 (1)](time-wave.md)时取同样的 $A$ 和 $\epsilon$。两稿的积分区间 $J$ 可以取相同的较小闭段，同时缩小允许的中心段。因为 $J$ 之外如果有原本需要的更大段，能量高斯提供固定负指数，而 $e^{j b(w)}I_j$ 与 $e^{j b(w)} I_j^0$ 的积分至多为任意小正指数。

在八旁更小固定实闭段，$e^{j b(w)} I_j^0(w)$ 在指数误差内等于一族有共同复邻域和共同上盖的解析函数。确实按[比较系数 (5) 之后的变量代换](cross-density.md#在高侧取相反次序)，只取 $a,b$ 都在一旁的固定小正段；下文此两个字母表示该稿的两个低端变量。其余项在实轴已有固定负指数。在保留的乘积段，解 $X=X(w,a,b)$ 对 $w$ 在共同小复邻域全纯，$D(a,X),D(b,X)$ 由[低端吸收 (5)](length.md)在共同邻域全纯有界。其指数是
$$
                    -j\big(\gamma(X,w)-\gamma(U(w),w)\big).
$$
括号在 $a=b=1$ 恒为零，对 $a,b$ 的两个实偏导在原实中心有正下界，故在共同小复邻域实部仍至少为 $c'(a-1+b-1)$。这给所称解析上盖。

因此当 $|\xi|\ge\epsilon j$ 时，将实轴向 $\operatorname{sgn}(\xi)i t$ 移一小固定高度，$|\xi| t$ 支付 $A j t^2$，两侧竖边由实高斯压小，$w_c$ 在严格内段，得到
$$
        \left|\int_J e^{-A j(w-w_c)^2+i\xi(w-w_c)}
                               e^{j b(w)} I_j^0(w)\,dw\right|
                             \le C e^{-c' j}.
$$
固定解析段以外只需实积分上盖。同[实际高频 (1)](time-wave.md)及[低频 (1)](cross-fourier.md)合并，得某 $c_1,c_2>0$，对 $w_c$ 在八旁一小段、$|\xi|\le e^{c_2 j}$，
$$
      \boxed{\quad
        \left|\int_J e^{-A j(w-w_c)^2+i\xi(w-w_c)}
                          e^{j b(w)}(I_j-I_j^0)(w)\,dw\right|
                                      \le C e^{-c_1 j}.
            \quad}
 \tag{4}
$$

## 正核将频率上限换成区间端点误差

取 $0<c_3<\min(c_1/4,c_2/2)$、$M=e^{c_3 j}$。在[逐角动量正核 (3)–(5)](production-each.md)的论证中改用
$$
                    k_j(x)=c_j M k(Mx)e^{-A j x^2}.
$$
$k$ 为同稿的正 Schwartz 核，Fourier 支撑可限在 $[-1,1]$，$c_j$ 使积分为一。对
$d\mu=e^{j b}I_j\,dw,\ d\nu=e^{j b} I_j^0\,dw$
使用 (4)，反演最多多付 $C M$，故卷积误差至多 $C e^{-c_1 j/2}$。比较测度密度在小段有共同上盖，于是对每枚内段上长度 $2/M$ 的窗，$\mu,\nu$ 的质量均至多 $C/M$。按端点距离的 $1/M$ 条带求和得
$$
               \sup_{V\subset J_0}
                     |\mu(V)-\nu(V)|\le C e^{-c_3 j}
 \tag{5}
$$
在八旁充分小的 $J_0$ 成立。对外段距离固定的部分用 $k$ 的快速尾和原测度的任意小指数上盖即可。乘 $2/\sqrt w$ 按分部积分仍同阶，由[非四体增益 (1)](production.md)及[动量条件 (1)](production-shape.md)再缩小 $J_0$ 并减小指数，得 (1) 第一行。第二行用[比较系数的渐近 (5)](cross-density.md)。

对 (2) 的窗可在第一式的积分内乘
$e^{j(b(w_j)-b(w))}$，该权在窗中有一致的模和总变差上盖，仍仅付指数小误差。代 $w=w_j+u/j$，乘子一致趋于 $e^{-b'(w_0)u}$，即得 (2)。在 (3) 的尺度上该乘子一致趋于一，端点误差也可忽略。
