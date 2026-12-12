# 小次数曲线的上同调与乘法

本次纸面推导，atlas-56。$X$ 是[题定](../../../problem.md)的光滑三维簇，$\rho(X)=1$，$H$ 是模挠 Picard 群的 ample 正生成元，$d=H^3$，$k=d^{1/3}$。$d$ 足够大时由[极小算术属一曲线的估计](singular-elliptic.md#结论)，$H$ 很 ample，且有绝对常数 $\epsilon>0$，使每个非空闭子概形 $D$ 在 $\dim D\le1$、$q_D=H[D]_1<\epsilon k$ 时有 $\chi_D=\chi(\mathcal O_D)\ge1$。零维情形取 $q_D=0$。另外对 $q_D\le d$ 有[支撑属界](support.md#定理-1)
$$
             \chi_D\ge-B(q_D),\qquad B(q)=4(q/k)^{3/2}.
$$

## 结论

对 $X$ 上所有维数至多一的闭子概形 $T$，记 $q=q_T$。无须假定约化、平面、Gorenstein 或纯维。

* 当 $q\le d$ 时，
$$
      \boxed{\quad h^1(\mathcal O_T)\le
                  8(q/k)^{3/2}+q/(\epsilon k).\quad}            \tag{1}
$$
* 有绝对常数 $\delta>0$ 使 $q\le\delta d$ 时，对所有 $a,b\ge1$ 有
$$
 H^0(T,aH)\otimes H^0(T,bH)\longrightarrow H^0(T,(a+b)H)
                       \quad\text{满射}.                         \tag{2}
$$
    $H|_T$ 的完整截面环由一次部分生成正次部分。这里用的是 $T$ 自身的截面，外部截面的限制须另行处理。

## 截面旗

令 $P$ 为维数至多一的凝聚层，$q_P=H[P]_1\le d$，令 $W\subset H^0(P)$，$F\subset P$ 为 $W$ 生成的子层。则
$$
            \chi(F)\ \ge\ \dim W - B(q_F)-q_F/(\epsilon k).    \tag{3}
$$
确实，对 $W\ne0$ 选 $F$ 的一个非零闭点纤维，在其上取一个非零线性泛函。复合在 $W$ 上的核是超平面，所生成的子层严格变小。再对这个较小子层的自身纤维重复，而不要求它到原纤维单射。得到完整旗，相邻子层的商非零且由一个全局截面生成，故为某个非空闭子概形 $D_i$ 的结构层。$\sum q_{D_i}=q_F$，其中至多 $q_F/(\epsilon k)$ 项次数至少为 $\epsilon k$，余者的 Euler 特征至少一。再用 $\sum B(q_{D_i})\le B(q_F)$ 即得 (3)。

当 $T$ 纯一维且 $q_T\le d$ 时，任一子层 $G\subset\omega_T$ 满足
$$
                         \chi(G)\le B(q_G).                     \tag{4}
$$
事实上 $G$ 纯，对偶 $G^\dagger=\mathcal H om_T(G,\omega_T)$ 的 Euler 特征为 $-\chi(G)$，一维循环相同。$\mathcal O_T\to G^\dagger$ 在各分量泛点满，像为某个闭子概形的结构层，余核长有限，见[曲线对偶](tree.md#低次有理树上的全部截面)。由属界即得 (4)。将 (3) 用于 $P=\omega_T$、$W=H^0(\omega_T)$，再用 (4) 与 Serre 对偶即有 (1)。去掉 $\mathcal O_T$ 中最大有限长子层不改变 $h^1$，所以 (1) 在一般情形成立。

## 超平面截面上的配对

选取 $\delta>0$ 足够小，再取 $k$ 足够大，使得
$$
        2B(v)+v/(\epsilon k)<v/2\quad(0<v\le\delta d).          \tag{5}
$$
比如可取 $\delta=1/4096$ 及 $k>8/\epsilon$。先设 $T$ 纯一维，$q\le\delta d$，取 $h\in H^0(T,H)$ 为非零因子，设 $D=(h=0)$，$\ell(D)=q$。令 $V$ 是 $H^0(T,H)$ 在 $D$ 上的像。断言 $V$ 的两两乘积张成 $H^0(D,2H)$。

反之，取非零线性泛函 $\lambda$ 杀掉这些乘积。在 $D$ 上选取 $H$ 的平凡化，视 $\lambda$ 为有限代数 $\mathcal O(D)$ 的线性泛函。取乘法配对 $(x,y)\mapsto\lambda(xy)$ 的核，即全体满足 $\lambda(xy)=0$ 对每个 $y$ 成立的 $x$。用此理想定义 $A\subset D$。则 $m=\ell(A)>0$，配对在 $\mathcal O(A)$ 上完美，$\lambda$ 是其对偶模的生成元。$V$ 在 $A$ 上的像全迷向，维数至多 $m/2$。又 $V$ 在 $A$ 上含单位，因为 $H$ 自由且 $A$ 有限。把 $\lambda$ 乘以这样的一个单位得到杀掉 $V|_A$ 的泛函 $\lambda'$，它仍生成对偶模。

写 $I=I_{A/T}$。考虑
$$
      P=\mathcal H om_T(I(H),\omega_T),\qquad W=H^0(P).
$$
由曲线对偶，$W=H^1(I(H))^\vee$，到 $H^0(A,H)^\vee$ 的像是 $V|_A$ 的零化空间，故 $\dim W\ge m/2$。层上有正合列
$$
      0\longrightarrow\omega_T(-H)\longrightarrow P
        \longrightarrow\omega_A(-H)\longrightarrow0.            \tag{6}
$$
这是对 $0\to I(H)\to\mathcal O_T(H)\to\mathcal O_A(H)\to0$ 取对偶。右项用有限闭浸入的对偶，也可在 Cartier 截面 $D$ 上取 $\mathcal H om_D(\mathcal O_A,\omega_D(-H))$。整体截面至右项的映射正是上述对偶映射，故其像包含 $\lambda'$。

令 $F\subset P$ 为 $W$ 生成的子层。由 (6) 有
$$
        0\to F_0\to F\to\omega_A(-H)\to0,\qquad
        F_0\subset\omega_T(-H).
$$
这里用到了 $\lambda'$ 生成对偶模。由 $\mathcal O_T\xrightarrow{h}I(H)$ 对偶，$P\hookrightarrow\omega_T$，因为源的余核有限长而典范层纯。故 $h$ 是 $F$ 的非零因子，且 $F/hF$ 满射到 $\omega_A(-H)$。若 $v=q_F$，因 $F/hF$ 的长度为 $v$，有
$$
                         m\le v\le q.
$$
由 (3) 和对 $F_0(H)$ 使用的 (4) 得
$$
      m/2\le\dim W\le\chi(F)+B(v)+v/(\epsilon k)
          \le m-v+2B(v)+v/(\epsilon k)<m-v/2\le m/2.
$$
矛盾，断言成立。这里 $F/hF$ 表示以 $h$ 乘 $F(-H)$ 得到的商。

## 曲线乘法

由断言，在 $D$ 上先乘以 $H$ 的一个在 $D$ 上可逆的截面的 $n-1$ 次方，便知 $H^0(T,H)$ 与 $H^0(T,nH)$ 的乘积张成 $H^0(D,(n+1)H)$，对每个 $n\ge1$ 成立。任一整体截面减去相应乘积和后在 $D$ 上为零，余项是 $h$ 与 $H^0(T,nH)$ 中截面的乘积。逐次应用即得 (2)。

一般的 $T$ 去掉有限长核得到纯曲线 $T'$，允许 $T'$ 为空。截面到 $T'$ 满射，且在核的支撑上取一个可逆的 $H$ 截面，即可把核中任意截面写成一个乘积，故同一结论成立。
