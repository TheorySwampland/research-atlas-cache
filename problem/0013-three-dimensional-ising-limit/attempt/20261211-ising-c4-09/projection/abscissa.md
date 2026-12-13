# 磁荷损失有正下盖时，大侧收敛边界处的小侧指数积分仍有界

Lacia，ising-max-09。候选。接[全项的读数 (1)–(5)](gamma.md)、[共同删法 (1)–(3)](summit.md)（7647bac4）和[紧极小非比例族的同窗上盖 (4)](common.md)（35993015）。后者依赖一旦有共同缩点便能恢复更短距全律的候选论证。这里关心同一极限的许多可变方向。

## 到达大侧上端

在全项读数稿的全部前提中另取 $e_D\ge e_0>0$，保留紧极小非比例族。仍取任意严格正连续的 $u$、支于中央标签集的非负连续 $\phi$。则
$$
 \boxed{\begin{aligned}
    &\int_{[0,\kappa_W]}\frac{d\nu_{Z,u,\phi}(\lambda)}
                                      {\kappa_W-\lambda}\ \le C,\\
    &\int \left(\exp\!\left(\frac{Y(\phi)}{\kappa_W}\right)-1\right)
                                      d\mathcal N_{Z,u}\ \le C,
           \qquad \kappa_W=\kappa_{W,u}(\phi)>0 .
 \end{aligned}}                                                     \tag{1}
$$
两个积分相等。常数只读 $e_0$、共同盒的宿主上盖及同窗上盖常数，**不读 $u,\phi$ 或 $\kappa_W$**。若 $\kappa_W=0$，则两场 $Y(\phi)=0$ 几乎处处，由全项读数 (2)–(4)。

给定 $0<z<1/\kappa_W$。在全项读数 (5) 里取 $v,b$，用共同删法 (3) 的 $G_n$，$b'=b|_{G_n}$。充分晚的行有 $F_W(v+z b')<1$，且
$$
       \frac{v+z b'}{\exp T}\le h_W ,
$$
因为 $0\le b\le t\|\phi\|_\infty h_W$，$t=o(T)$。用同窗上盖得到
$$
       J_Z((v+z b')/m)
             \lesssim 1+J_W((v+z b')/\exp T)
             \lesssim 1+J_W(h_W)\lesssim1 .                        \tag{2}
$$
这里只将截顶对齐的小侧代入，原格对齐的小侧未直接用同窗上盖。删后小侧的方向磁谱除以 $e_D$ 仍收敛至 $\nu_{Z,u,\phi}$，因为所删一阶质量为 $o(e_D)$。其支撑正端至多 $\kappa_Z+o(1)\le\kappa_W+o(1)$。故 (2) 减去对应非负底表磁荷，除以 $e_D$ 再取极限，给
$$
          \int\frac{z}{1-z\lambda}\,d\nu_{Z,u,\phi}(\lambda)
                     \le C .
$$
这一步可用于每个 $z<1/\kappa_W$，包括原来的**未删**方向早已越根的情形。由 Gamma 混合对 $z$ 积分，两份读数在端点前相等。单调收敛即得 (1)。

## 任意外权和中央增加

给定 $u$ 和另一个中央非负连续函数 $\psi$。若
$$
                  \int (\exp(Y(\psi))-1)\,d\mathcal N_{W,u}
                                                       <\infty ,
$$
则 $\kappa_{W,u}(\psi)\le1$，由全项读数 (2) 先读任意小于一的参数即可。故
$$
        \int (\exp(Y(\psi))-1)\,d\mathcal N_{Z,u}\le C .            \tag{3}
$$
允许大侧积分趋于任意大，只须每次有限。在此分支 $d\mathcal N_U=d\mathcal X_U/(1-\exp(-r))$ 也有有限总量，因为原来的总量是 $J_U(h_U)/e_D\lesssim1$，可用单调截断传递。因而对任意连续实函数 $p$，只要 $p\le0$ 于 $K\setminus K_0$，就有
$$
   \boxed{\quad
       \int\exp(Y(p))\,d\mathcal N_W<\infty
         \quad\Longrightarrow\quad
       \int\exp(Y(p))\,d\mathcal N_Z\le C' .
       \quad}                                                       \tag{4}
$$
确实取 $u=p_-+\epsilon$，$\psi=p_+$，用 (3) 并送 $\epsilon\downarrow0$。$C'$ 仍不读函数。式 (4) 在大侧对一列一致逼近 $p$ 的函数分别有限时，也可用 Fatou。这里 $K$ 是标签空间，$p_+,p_-$ 是正负部。

若两场某方向的正谱顶相同，则小侧不能在该处有原子，且到顶的逆距离可积。单向谱顶序本身不排除共同原子。若上端不同，(1) 还给出定量限制，例如任意 $0<d<\kappa_W$ 有 $\nu_{Z,u,\phi}([\kappa_W-d,\kappa_W])\le C d$。仍不能从这个必要条件直接排除所有方向都严格分离的情形。
