# 无噪声时的解析对偶与共同磁化插值

设已选定原格二点极限 $K=A|\cdot|^{-p}$，$1<p<3/2$，取两条场切线 $X,Y$。仍在[固定磁化稿](mean.md)的开盒 $D$ 中工作。本页用[原格次高斯上界](subgaussian.md)和[二次磁化的一侧逆协方差估计](partial.md)把[相对压强方程](conjugate.md)直接写在零噪声处。记 $\mathcal H=L^2(D)$，对磁源 $h\in V$ 和磁化 $m\in V^*$ 分别用坐标
$$
                      v=K^{1/2}h,\qquad r=K^{-1/2}m
$$
等距识别到 $\mathcal H$。以下不带下标的内积均在 $\mathcal H$ 中。

## 全部真实方差方向都有解析响应

写 $P_i(v)$ 为坐标 $v$ 所对应的压强，$\Gamma_i(r)$ 为它的 Legendre 对偶，$i=X,Y$。设
$$
      v_i=D\Gamma_i(r),\qquad A_i=D^2 P_i(v_i).
$$
则 $P_i,\Gamma_i$ 都在 $\mathcal H$ 上实解析，两份梯度互逆，$A_i$ 正且有界可逆。对每个固定 $r$ 及其一个邻域，
$$
  c_r I\preceq A_i\preceq C_r I,\qquad
  \|(A_i-I)K^{1/2}\|_{\rm HS}\le C_r .                              \tag{1}
$$
原测试坐标下的真实截断二点是 $C_i=K^{1/2} A_i K^{1/2}$，这里有界可逆的是方差坐标下的 $A_i$。

确实，零场指数矩上界 $E e^{X(h)}\le e^{C\|v\|^2}$ 给归一坐标下的矩母函数在复 Hilbert 空间中整，取实压强得到实解析。用倾斜密度的二阶矩和零场四阶矩控制 Hessian 上界，用[固定磁化稿 (6)](mean.md)控制下界。该稿的强制性证明给每个 $r$ 的唯一最优源，且局部有界。故梯度全局互逆，局部解析性由逆映射定理给出。最后取倾斜密度 $F_i$，由[二次磁化稿 (2)](partial.md)，未截断二点与零场二点之差乘右侧 $K^{-1/2}$ 后为 Hilbert–Schmidt。截断项同样如此，因为 $m=K^{1/2}r$。得 (1)，且该 Hilbert–Schmidt 映射也局部实解析，因为 $F_i$ 在 $L^2$ 中局部实解析。

## 局部迹意义下的无漂移方程

令 $J=\Gamma_X-\Gamma_Y$，对 $0\le s\le1$ 取
$$
 \Gamma_s=(1-s)\Gamma_X+s\Gamma_Y,\qquad
 A_s=((1-s)A_X^{-1}+s A_Y^{-1})^{-1}.
$$
在 $r$ 处取相应的源 $v_s=D\Gamma_s(r)$。紧支于 $D$ 内的非负有界乘子 $b$ 与概率磨光 $S_a$ 定义
$$
 B_a=K^{1/2}S_a^* b S_a K^{1/2}.
$$
对每个 $a>0$ 这是迹类。精确有
$$
            \boxed{\quad
 \lim_{a\downarrow0}\operatorname{Tr}
        \left(B_a \int_0^1 A_s D^2J(r) A_s\,ds\right)=0 .
            \quad}                                                     \tag{2}
$$
事实上 $\partial_s A_s=A_s D^2J A_s$，故等式是两份真实截断二点在相同磁化 $m$ 下的[磨光对角差消失](mean.md)。对 $V$ 中任意倾斜源也可直接由 $F_i\in L^2$ 与中心化平方的均方消失得到。

可以将 (2) 写成常系数的主项和有限的余项。令 $B_0=K^{1/2} b K^{1/2}$，$R_s=A_s-I$，$T=D^2 J(r)$，则
$$
 \lim_{a\downarrow0}\operatorname{Tr}(B_a T)
      =-\int_0^1\operatorname{Tr}\left[
          b K^{1/2}
              (R_s T+T R_s+R_s T R_s)
                                  K^{1/2}\right]\,ds .                  \tag{3}
$$
这里 $R_s K^{1/2}$ 和 $T K^{1/2}$ 都是 Hilbert–Schmidt，范数对 $s$ 一致有界。理由是 $(A_i^{-1}-I)K^{1/2}=-A_i^{-1}(A_i-I)K^{1/2}$，再在 $A_s$ 的逆上使用同一关系。故右边每项至少有两个 Hilbert–Schmidt 因子，移走强趋于恒等的磨光合法。左边不能仅凭此论证改作普通 $\operatorname{Tr}(B_0 T)$。

## 插值的平方缺口

记 $C_s=K^{1/2} A_s K^{1/2}$，$M_s=s A_X+(1-s) A_Y$。有普通 Hilbert–Schmidt 平方表示
$$
 \begin{aligned}
 \lim_{a\downarrow0}\operatorname{Tr}\bigl(bS_a(K-C_s)S_a^*\bigr)
         -\int b\,m^2
 &=s(1-s)
     \|M_s^{-1/2}(A_X-A_Y)K^{1/2} b^{1/2}\|_{\rm HS}^2 .              \tag{4}
 \end{aligned}
$$
只需代入[相对压强稿 (4)](conjugate.md)所用的算子算术与调和平均之差恒等式，再用 (1) 移去磨光。对任意固定 $0<s<1$，只要在该 $r$ 有 $A_X\ne A_Y$，就能在某个内盒取 $b$ 使 (4) 右边严格正。这使用了 $K^{1/2}$ 的稠密值域。

(2) 至 (4) 都是对任意两枚同二点切线的约束。$\Gamma_s$ 的对偶在 $v_s$ 处的 Hessian 确为 $A_s$，但尚无证据说明它也来自原 Ising 场。因而这里保留 (4) 的损失，不用端点的平方恒等式去消去中间项。
