# 条件信息二阶差里每个偶次项都非负

沿用[二阶响应 (1)–(5)](responsebound.md)的记号和矩阵逼近前提。用 $M=B$、$N=B\vee Q$、$d=d(P:Q\mid B)$，对 $P$ 中自伴 $A$ 及 $\xi=A\Omega$ 写
$$
 \chi(\xi)=\int_0^\infty\langle\xi,
         ((1+t\Delta_N)^{-1}-(1+t\Delta_M)^{-1})\xi\rangle
                                                \frac{dt}{1+t}.
$$
这里给出去掉原估计中两次对数的证明。还会在[角序热间隔](fan.md)用到它的高矩形式。

## 1　有限层的正部迹

在三份有限矩阵层，先取 $\omega(A)=0$ 和 $\|A\|\le1$，效果 $(1\pm sA)/2$ 给出对称两值测量。记 $\rho=\rho_V$ 和 $\delta=\delta_V$ 为 $V=M,N$ 上的密度和扰动，$\operatorname{Tr}\delta T=\omega(AT)$。令 $Z_l=(\rho+l)^{-1/2}\delta(\rho+l)^{-1/2}$。则 $k\ge1$ 时
$$
 \boxed{\quad
    c_k(V)=\frac1{2k}\int_0^\infty\operatorname{Tr} Z_l^{2k}dl
     =\int_0^1 t^{2k-2}
        \sum_{\pm}\operatorname{Tr}(\pm\delta-t\rho)_+\,dt .
        \quad}                                                       \tag{1}
$$
确实，$l,t>0$ 时 $\pm Z_l-t$ 的严格正本征值个数，按合同惯性等于 $\pm\delta-t\rho-tl$ 的严格正本征值个数。先对 $l$ 积分便给 $t^{-1}\operatorname{Tr}(\pm\delta-t\rho)_+$。用 $|Z_l|\le1$ 和谱计数的分层积分即得 (1)，无需可逆密度。

由 $\operatorname{Tr}Y_+=\sup_{0\le T\le1}\operatorname{Tr}YT$ 和边际相容性，(1) 中每个符号、每个 $t$ 的正部迹均有 $N$ 项大于等于 $M$ 项。由[二阶响应 (2)–(3)](responsebound.md)，$|s|<1$ 时测量后的条件互信息为
$$
         \sum_{k\ge1} s^{2k}\big(c_k(N)-c_k(M)\big)
                    \ \ge\ s^2\chi(A\Omega)/2 .
$$
此处 $\chi$ 取有限层补零预解。左边至多 $d$，送 $s\uparrow1$ 即得
$$
      \chi(A\Omega)\le2d
         \quad\text{于中心化自伴压缩},\qquad
      \chi(A\Omega)\le 8\|A\|^2 d
         \quad\text{于任意有界自伴元}.                               \tag{2}
$$
常数项对图差无贡献。第二式用 $A-\omega(A)$ 再缩放。由同一稿的矩阵逼近和 Fatou，(2) 过渡到真空标准代数。若只有端点内部的矩阵因子上确界，仍可先取允许内部逼近的子代数用 (2)。

## 2　只有高矩时

设自伴 $A$ 从属于 $P$，且存在 $a\ge 1/2$ 及 $V>0$ 使
$$
          \omega(|A|^m)^{1/m}\le\sqrt V\,m^a
                                \qquad(m\ge2\ \text{偶}).
$$
则
$$
 \boxed{\qquad
            \chi(A\Omega)\le C_a V d\log^{2a}(e/d)
                                      \qquad(0<d<1/4).
             \qquad}                                                 \tag{3}
$$
取最小偶数 $m\ge 4\log(e/d)$，在 $2\sqrt V\,m^a$ 作谱截断。截尾向量的普通平方范数至多 $V m^{2a}2^{2-m}$，它的 $\chi$ 也不超过这个数，见[二阶响应第 2 节](responsebound.md)。截断部分用 (2)，对 $\sqrt\chi$ 用三角不等式即得。$d=0$ 时逐份截断后送极限。也可用共同上盖 $d_*\in[d,1/4)$ 选取 $m$ 和截断，则右侧改用 $d_*$ 成立。

例如次高斯面磁窗只需一份对数。这对单张面仍不改[磁薄窗 (2)](packet.md)第三行的 $n_X(\epsilon^2)$。下一篇按角序在一个色类内同时测许多不同平面上的磁窗，才将其改成 $n_X(\epsilon)$。
