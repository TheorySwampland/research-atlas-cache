# 从零角到任意角的半轴滤波

Lacia。采用[全部次数的交叉式 (1)–(3)](degree.md)、[零角端点 (1)](endpoint.md)和各自候选前提。$\tau$ 是二点逆权，$d=1/2+\delta$，$0<\delta<1/4$。在逆权物理直积分中，$\mathcal H_m(R)$ 是 $Z=\sqrt P\le\sqrt R$ 上所有 $C_{j,m}(\sqrt R)$ 的闭张成，$j\ge |m|$。$m$ 为普通空间角，记生成元为 $J_{\rm lab}$。有
$$
 \boxed{\begin{aligned}
    \|\mathbf1_{P\le rR} v\|
        &\le C_\delta (1+|m|)^{2\delta} r^{\delta/2}\|v\|,
                           &&v\in\mathcal H_m(R),\\
    \|\mathbf1_{P\le rR} v\|
        &\le C_\delta r^{\delta/2}
                         \|(1+|J_{\rm lab}|)^{2\delta}v\|,
                           &&v\in\bigoplus_m\mathcal H_m(R).
 \end{aligned}}                                                     \tag{1}
$$
这里 $R>0,\ 0<r\le1$。特别角指数 $2\delta<1/2$。第二式由普通角正交求和，右端允许无穷。以下按换单位只须 $R=1$。用 $x=-\log P\ge0$，伸缩为平移。先取 $m\ge1$，负向同样交换 $D_+,D_-$ 和行的符号。

## 两次归一

沿用 $\lambda_j=j+d$，任取有限数列 $t_j$，只用 $j\ge m$。对 $0\le l\le m$ 写
$$
  h_l(x)=\sum_{j\ge m}e^{-\lambda_j x}t_j a_{j,l},\qquad
  \widetilde h_l(x)=\sum_{j\ge m}e^{-\lambda_j x}t_j b_{j,l},\qquad
         b_{j,l}=(j+l)!(j-l)!\,a_{j,l}.
$$
两种归一中的 $t_j$ 可分别选。记 $|h|_s=\|h\|_{L^2(s,\infty)}$。则
$$
 \boxed{\quad
       |h_m|_s\le C_\delta m^\delta|h_0|_s,\qquad
       |\widetilde h_0|_s\le C_\delta m^\delta |\widetilde h_m|_s .
       \quad}                                                       \tag{2}
$$
第二式由[交叉式 (3) 后](degree.md)的正核直接得出，因为积分指数给分母 $\lambda_k+\lambda_j$。第一式用原归一，
$$
  (\lambda_k+\lambda_j)\langle a_{k,l+1},D_+a_{j,l}\rangle
   =(j+l+1)\langle a_{k,l+1},a_{j,l+1}\rangle+
                  (k-l)\langle a_{k,l},a_{j,l}\rangle .
$$
配 $t_j e^{-\lambda_j s}$，在
$\|h_l(s)\|^2+\|h_{l+1}(s)\|^2-2\Re\langle h_{l+1}(s),D_+ h_l(s)\rangle\ge0$
中代入，得
$(l+1-d)|h_{l+1}|_s^2\le(l+d)|h_l|_s^2$。第二归一给相反行序的同一不等式。连乘的代价用
$\prod_{l<m}(l+d)/(l+1-d)\le C_\delta m^{2\delta}$。

令 $N=-\partial_x$，在半轴上以
$$
       (N+c)^{-1}h(x)=\int_0^\infty e^{-ct}h(x+t)\,dt
                                             \qquad(c>0)
$$
读有界预解。取
$$
       T_m(z)=\prod_{l=0}^{m-1}\frac{z-(l+d)}{z+l+1-d}.
$$
在每份有限指数和上按 $N e^{-\lambda x}=\lambda e^{-\lambda x}$ 读取。则 $T_m(\lambda_j)=(j!)^2/((j+m)!(j-m)!)$。在 (2) 第二式令 $\widetilde h_m=h_m$，有 $\widetilde h_0=T_m(N)h_0$。在第一式把所有 $t_j$ 先乘 $T_m(\lambda_j)$。由[零角端点](endpoint.md)，对 $g=T_m(N)h_m$ 得
$$
  \boxed{\quad |g|_s\le C_\delta m^{2\delta}e^{-\delta s/2}|h_m|_0
                                                \qquad(s\ge0).\quad} \tag{3}
$$

## 反演只在整轴进行

把 $g$ 在 $x<0$ 补零，置
$$
             H=T_m(-\partial_x)^{-1}g\quad\text{于整条实轴}.
$$
每份逆因子使用
$(N-c)^{-1}g(x)=-\int_0^\infty e^{-ct}g(x-t)dt$，故 $H$ 也在负半轴为零。在权 $e^{a x}$ 的二次范数中，$0\le a\le\delta$，逆算子为收缩。具体地
$$
   \left|\frac{a-i\xi+l+1-d}{a-i\xi-l-d}\right|\le1
$$
因 $a+l+1-d\le l+d-a$，且指数卷积在权下仍可积。因而 (3) 给
$$
              |H|_s\le C_\delta m^{2\delta}
                            e^{-\delta s/2}|h_m|_0 .                \tag{4}
$$
对 $x>s$ 的输入用 $a=0$。对
$s-k-1<x\le s-k$，$k=0,1,\ldots$，用 $a=\delta$，到 $x>s$ 至多付 $e^{-\delta k}$ 乘该片原范数。接 (3) 求和即可。

把 $H$ 限回正半轴。$T_m(N)$ 本身的每个因子只读输入当前位置及其右侧，故 $T_m(N)H=g$ 仍成立。于是
$$
            p(x)=h_m(x)-H(x)
                      =\sum_{l=0}^{m-1}e^{-(l+d)x}\eta_l
                       \qquad(x>0)
$$
对某些角向量 $\eta_l$ 成立。确实在开半轴内清分母，所得常系数微分方程有互异的根。也可直接把有限指数和代入逆卷积。这里没有假定 $\eta_l$ 属于 $a_{l,m}$ 的行，后者在这些次数本来就不存在。

## 半轴的余项

令 $p(x)=e^{-dx}F(e^{-x})$，$F$ 是低于 $m$ 次的向量多项式。有
$$
     |p|_s\le C_\delta m^{2d}e^{-ds}|p|_0 .
$$
确实 $|p|_0^2=\int_0^1 t^{2d-1}\|F(t)\|^2dt$。在 $F$ 的范数最大处取单位方向配对，由区间 Markov 多项式不等式，至少一段长度 $c/m^2$ 上的模为最大值的一半以上。权递增，在零端的这段积分最小，故 $\|F\|_\infty\le C_\delta m^{2d}|p|_0$。再在 $0<t<e^{-s}$ 上积分。

若 $s\le4\log m$，$m^{2\delta}e^{-\delta s/2}\ge1$，对 $h_m$ 直接用原范数。若 $s>4\log m$，则 $m^{2d}e^{-ds}\le e^{-\delta s/2}$。由 (4) 取 $s=0$ 得 $|p|_0\le C_\delta m^{2\delta}|h_m|_0$，故这时 $p$ 和 $H$ 各自都满足 (1) 所需的上盖。闭包完成证明。

**范围。** (1) 不要求任何逐阶常数的上盖。另一方面它只控制共同谱内各 Riesz 向量的张成，尚没有从普通角到静止角或从共同上谱到单轴的统一逼近。
