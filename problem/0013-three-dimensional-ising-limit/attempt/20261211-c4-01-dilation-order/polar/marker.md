# 双窗零点和一枚磁标共用的矩阵

本端 ising-c4-01，Lacia。候选。在[双窗表示 (1)][block]之外加一枚非负磁标，让零点和磁荷用同一个算子。借助双圆盘的最小酉实现，允许复 Hilbert 空间。每次固定一对窗和一枚磁标，不主张不同标或不同对共用同一个表示。

## 结论

在固定三维临界最近邻零场自由态的任一实际磁切线 $Z$ 上，允许乘固定正常数。令 $f,g$ 为非零非负光滑紧支窗，$w=tf+sg$，记
$$
 \begin{aligned}
       M(w)&=E e^{iZ(w)},&
       H(w)&=\mathcal L_Z(\sin Z(w)),&
       J(w)&=H(w)/M(w),\\
       I_f&=\mathcal L_Z(Z(f))=\int f,&
       G(f,g)&=E[Z(f) Z(g)].
 \end{aligned}
$$
磁泛函用[远端极限 (3)][charge]。也可把 $\mathcal L_Z(V)$ 换成 $E[V Z(m)]$，其中 $m$ 是固定非负光滑紧支窗，相应 $I_f=G(f,m)$。同样适用于有限连通零场铁磁图和非负自旋线性标，积分换站和。

存在两个复 Hilbert 空间的正交直和、其上的自伴 Hilbert–Schmidt 算子 $T$ 及向量 $b$，写
$$
      W=W(t,s)=\operatorname{diag}(tI,sI),\qquad
      T=\begin{pmatrix}D&Q\\ Q^*&E\end{pmatrix},\qquad
      b=\binom{b_f}{b_g}.
$$
则对所有复 $t,s,u$，
$$
 \begin{aligned}
    \boxed{\quad M(w)-iuH(w)
        =e^{-iu b^* W b}\det{}_2(I-(T+iu bb^*)W).\quad}             \tag{1}\\
    M(w)=\det{}_2(I-TW),\qquad
    J(w)= b^*W(I-TW)^{-1} b,\qquad
    \|b_f\|^2=I_f,\quad \|b_g\|^2=I_g,\quad \|Q\|_2^2=G(f,g).       \tag{2}
 \end{aligned}
$$
分式在 $M\ne0$ 处使用。$D,E,T$ 的非零谱分别是 $f,g,f+g$ 的正负倒根，计入重数。对实 $\alpha,\beta$ 还可把 (1) 中 $iu$ 取为 $\alpha$，在固定实方向 $W=W(\beta,1)$ 读出 $M-\alpha H$ 的零点。特别 $W$ 非负时是同一自伴算子的秩一扰动作用于相同的两窗权重。

## 有限逼近和上半平面

在正键支撑连通的有限图上，令 $m\ge0$ 是一枚非零标，$S_m=\sum_j m_j\sigma_j$。取充分大的偶整数 $N$，写
$$
  A_N(t,s)=\prod_j(1+i t f_j\sigma_j/N)^N
                   (1+i s g_j\sigma_j/N)^N,\qquad
  M_N=E A_N,\qquad H_N=-i E(S_m A_N).
$$
翻号给 $M_N$ 实系数偶、$H_N$ 实系数奇，奇偶指同时变号。取
$$
      d_1=N|\{j:f_j>0\}|,\qquad d_2=N|\{j:g_j>0\}|.
$$
$M_N$ 的 $t^{d_1}s^{d_2}$ 系数非零，因为每个自旋都取偶次幂。$H_N$ 无此项。故 $p=M_N-icH_N$ 对每个 $c>0$ 有双次数 $(d_1,d_2)$，$p(0,0)=1$。

当 $\Im t,\Im s>0$ 时，Lee–Yang 给 $M_N\ne0$，且
$$
               \Im(H_N/M_N)\ge0,\qquad p\ne0.                        \tag{3}
$$
为核对符号，提取每站自旋为负的非零因子，余下自旋为正的活动量为
$$
            x_j=\left(\frac{1+i t f_j/N}{1-i t f_j/N}
                        \frac{1+i s g_j/N}{1-i s g_j/N}\right)^N .
$$
活跃站模严格小于一，其余等于一。边界站先略微向内，后由 Hurwitz 取极限，$M_N(0,0)=1$ 排除恒零。其余站全在开圆盘时，关于第 $j$ 站的多项式为 $a x_j+b_0$，由无零性知 $|a|\le |b_0|$。故磁化 $(a x_j-b_0)/(a x_j+b_0)$ 实部非正，此式在边界处由连续性保留。对 $m$ 求和乘 $-i$ 给 (3)。

$M_N,H_N$ 在实平面没有共同零点。实 $t,s$ 时 $A_N$ 是正的无自旋因子乘 $e^{i v\cdot\sigma}$，其中
$$
              v_j=N\arctan(t f_j/N)+N\arctan(s g_j/N).
$$
在任一实根，$H_N$ 为同一因子乘原图特征函数在 $v$ 沿 $m$ 的负导数，由[实根的严格法向][normal]非零。于是 $p,p^\#=\overline{p(\bar t,\bar s)}$ 在 $\mathbb C[t,s]$ 中互素。否则取正斜率射线 $(t,s)=(a z,b_1 z)$，使一枚非常数公因子限制后仍非常数。这枚因子必有根，因整除实稳定的 $M_N$，该根必实，矛盾。

## 双圆盘最小实现及正规化

取 Cayley 变换
$$
         x=\frac{1+i t}{1-i t},\qquad t=i\frac{1-x}{1+x}
$$
及 $y,s$ 的同式。令
$$
          q(x,y)=(1+x)^{d_1}(1+y)^{d_2}p(t,s).
$$
$q(0,0)=p(i,i)\ne0$，$q(1,1)=2^{d_1+d_2}$。开双圆盘内无零。反射多项式
$$
      \widetilde q(x,y)=x^{d_1}y^{d_2}\overline{q(1/\bar x,1/\bar y)}
                   =(1+x)^{d_1}(1+y)^{d_2}p^\#(t,s)
$$
有双次数 $(d_1,d_2)$。可选充分小的 $c>0$ 使 $q$ 本身也有该双次数，因其最高交叉系数是 $p(-i,-i)$，在 $c=0$ 且 $N>\max_j(f_j,g_j)$ 时正。$q,\widetilde q$ 互素，因为 Cayley 代换在各自的有限坐标图上可逆，唯一可能引入的因子 $x+1,y+1$ 已由原多项式的双次数排除。

由 (3)，$\widetilde q/q=(1+icH_N/M_N)/(1-icH_N/M_N)$ 模不超过一，在双圆周上几乎处处模为一。应用 [Knese 综述定理 3][knese]的双圆盘最小酉实现，证明见 [Knese 定理 1.1、1.4][minimal]，相关行列式见 [Bickel–Knese–Pascoe–Sola §2.4][bkps]。记 $d=d_1+d_2$，$X=\operatorname{diag}(xI_{d_1},yI_{d_2})$。存在 $1+d$ 阶酉矩阵
$$
      U=\begin{pmatrix}a&B\\ C&L\end{pmatrix},\qquad
      \frac{\widetilde q}{q}=a+B X(I-LX)^{-1}C .
$$
右侧的分母可用 $\det(I-LX)$，由互素性 $q$ 整除该式。二者双次数上界都是 $(d_1,d_2)$，且 $q$ 达到两个上界，故
$$
             q=q(0,0)\det(I-LX).
$$
这里矩阵大小很重要，额外状态可能产生不能消去的行列式因子。由 $q(1,1)\ne0$ 知 $I-L$ 可逆。代回 $X=(I+iW)(I-iW)^{-1}$，$1+x=2/(1-it)$，在原点用 $p(0,0)=1$ 除掉常数，得
$$
       p(t,s)=\frac{\det(I-L-i(I+L)W)}{\det(I-L)}
              =\det(I-SW),\qquad S=i(I-L)^{-1}(I+L).
$$
直接乘出
$$
       \Im S=(I-L)^{-*}(I-L^*L)(I-L)^{-1}
             =(I-L)^{-*}B^* B(I-L)^{-1}=c\,bb^* .
$$
最后一步正是一个标的秩一性。取 $T=\Re S$，实虚部均按伴随定义。由转置及 $\det(I-AB)=\det(I-BA)$，$p^\#=\det(I-S^*W)$。秩一行列式关于系数仿射，比较 $p,p^\#$ 得
$$
     M_N=\det(I-TW),\qquad H_N=M_N b^* W(I-TW)^{-1}b .
$$
故原来选取的 $c$ 已经消去。$M_N$ 无一次项，故 $\operatorname{Tr}TW=0$，加回二阶正则化得到 (1) 的有限版，尤其前面的指数为负号。$H_N$ 的一次项给 (2) 的两个向量长度，$-\log M_N$ 的混合二次项给 $\|Q\|_2^2$，同站分成两个括号故这三项都没有 $1/N$ 修正。

## 传给切线

固定图先送偶数 $N\to\infty$。实际切线再按自由耗尽与格宽列取极限。磁标若是远端，先用固定远处的非负窗 $Z(\rho_y)$ 除以 $E[Z(\varphi)Z(\rho_y)]$，其中 $\rho,\varphi$ 为非负光滑紧支概率窗，最后送 $|y|\to\infty$。由[磁泛函 (2)–(3)][charge]，在每张固定复紧集内可这样用有限图同时逼近 $M,H$ 及其导数。具体地，在固定支撑盒内，归一远标对 $V$ 的读数受 $C E|V|$ 上盖，对复指数和导数用一致指数矩，即可从逐点逼近得到复紧集上一致逼近。取一条对角列。

沿此列照[双窗紧性证明][block]，整体谱平方尾一致趋零。每块作 Gram–Schmidt 时先放本块的 $b_f$ 或 $b_g$，再依次放整体特征向量在本块的投影。于是前 $k$ 个特征向量及 $b$ 均在两块各前 $k+1$ 维，且 $b$ 一致有界。提取子列使 $b$ 强收敛，$T$ 在 Hilbert–Schmidt 范数下强收敛。秩一项也强收敛，由同页正则化行列式的连续性得 (1)，先在原点附近再经延拓得 (2)。整个过程中不要求 $T$ 一次可迹，也不要求同一对窗的矩阵唯一。

## 磁荷导数和三次读数

在实 $t$ 且 $M(tf)\ne0$ 时记 $R(t)=(I-tD)^{-1}$。对 (2) 关于 $s$ 在零求导，利用 $W(I-TW)^{-1}=(I-WT)^{-1}W$，得
$$
            \boxed{\quad D J(tf)[g]
                  =\|b_g+t Q^* R(t)b_f\|^2 .\quad}                \tag{4}
$$
对复 $t$ 则把平方模换成左右两边均按 $t$ 全纯延拓。实 $t$ 上也有 $D J(tf)[f]=\|R(t)b_f\|^2$，故
$$
          \big|\sqrt{D J(tf)[g]}-\sqrt{I_g}\big|
           \le |t|\,\|Q\|\sqrt{D J(tf)[f]} .                       \tag{5}
$$
记 $P(f)=[t^3]J(tf)$ 及对应对称三线性型，则
$$
 \begin{aligned}
        P(f)&=\|D b_f\|^2,\\
        3P(f,f,g)&=\|Q^* b_f\|^2+2\Re\langle D b_f,Q b_g\rangle,\\
        |3P(f,f,g)-\|Q^* b_f\|^2|
             &\le 2\|Q\|\sqrt{P(f) I_g}.                           \tag{6}
 \end{aligned}
$$
交换两窗亦然。由[交叉块上界 (2)][block]，(5)–(6) 中 $\|Q\|$ 可用任意 $p\ge2$ 的 $(S_p(f+g)-S_p(f)-S_p(g))^{1/p}$ 支付。这里混合读数有交叉内积，尚不能从不同场在各正窗上的零点逐项有序，得到[所需的混合三次序][cubic]。

[block]: ../audit/block.md
[cubic]: ../rank/cubic.md
[normal]: ../angle/tube.md#关于正图的基本事实
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[knese]: https://arxiv.org/pdf/2409.14604#page=12
[minimal]: https://arxiv.org/pdf/1907.13191#page=2
[bkps]: https://arxiv.org/pdf/2109.07507#page=35
