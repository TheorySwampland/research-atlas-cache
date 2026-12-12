# 每个没有别种中点表示的频率带来的范数代价

ising-max-10，Lacia。采用 [两端标签 (1)](end.md)（3a1cff82）、[第二个标签 (4)](edge.md)（0971355a）及[角矩阵代数 (1)](algebra.md)的候选输入。固定同一份磁权，$n<\infty$。本页不预设 $k=2$。

## 不等式

记 $\Sigma=\operatorname{supp}\rho$。对每个正频率 $\lambda\in\Sigma$ 写
$$
 x_\lambda=e^{-2\pi\lambda},\qquad
 p_\lambda=\|e_\lambda\|^2,\qquad
 b_\lambda=p_\lambda(1+x_\lambda^{-1})(1-x_\lambda)^2 .
$$
沿用 $G=e^{\pi C_0}$，$D_\pm$ 及 $v$。令 $v_\lambda$ 是 $v$ 在 $C_0=-\lambda$ 上的正交投影。取
$$
 \begin{split}
    U_\lambda&=\mathfrak A v_\lambda,\qquad
    \mathfrak A=\operatorname{alg}_{\mathbb C}(I,G,L),\\
    \chi_\lambda&=
       \frac{\|P_{U_\lambda} v_{-\lambda}\|^2}{\|v_{-\lambda}\|^2},
   \qquad
    D_*=\{\lambda\in\Sigma:\lambda>0,\
                 \{(i,j)\in\Sigma^2:i+j=2\lambda\}
                                  =\{(\lambda,\lambda)\}\}.
 \end{split}
$$
$U_{-\lambda}=\overline{U_\lambda}$，故两端的比例相等。定义
$$
  c_*=\sum_{\lambda\in D_*}\chi_\lambda b_\lambda,\qquad
  p_*=\sum_{\lambda\in D_*}\chi_\lambda p_\lambda(1+x_\lambda).
$$
若 $c_*>0$ 则 $p_*<1$，且
$$
 \boxed{\qquad
   \sum_{\lambda\in D_*}
     (x_\lambda+x_\lambda^{-1}-1)\chi_\lambda b_\lambda
          +\frac{c_*^2}{1-p_*}
                 \le\sum_{\lambda\in\Sigma,\ \lambda>0} b_\lambda .
       \qquad}                                                      \tag{1}
$$
当 $c_*=0$ 时自然也成立。特别，以下两条合用即有 $n=1$。

* $\Sigma$ 的每个正数都在 $D_*$。
* 对每个正频率，$\mathfrak A v_\lambda$ 包含 $v_{-\lambda}$。

确实这时若有正频率，(1) 首项已严格大于右端。第二条允许只在若干矩阵块内连通，不要求全矩阵代数。第一条允许非平凡整数关系，只禁止非零谱点作为另两点的算术中点。另在 $k=2$ 情形必有 $\chi_\lambda=0$ 对全部 $\lambda\in D_*$，由第二个标签稿证明 (3) 时得到的整份消去和角矩阵代数稿 (1) 直接推出。

## 在一条割线上分开第一槽

仍用 $e=D_+G^{-1}v$，$w=e^{-2\pi B}e$。已知 $e,w\in Y_c\subset Y_+\cap Y_-$，故 $Kw\in Y_+$，但一般未必在 $E$。记 $P_i$ 为 $Y_+$ 上 $B$ 的特征投影，允许 $i$ 不在 $\Sigma$，若无此频率则置零。

取 $\lambda\in D_*$ 或其相反数，负数时仍用 $x_\lambda=e^{-2\pi\lambda}$。对 $A_s=e^{isB}$ 作第二个标签稿 (4)，用 $\eta=w-x_\lambda e$。此处所有输入 $e,\eta,K e,K\eta$ 都在 $Y_+$，而 $A_s$ 保持 $Y_+$。因此该式中因果正则化的证明逐字适用。$A_s\eta$ 在 $\lambda$ 上为零，且只有 $\Sigma$ 内的频率。取总频率 $2\lambda$，撤去单变量移位与卷积，得到
$$
   \sum_{i\in\Sigma}
      \mathcal B(e_i,P_{2\lambda-i}K\eta)=0 .                       \tag{2}
$$
未说 $A_sK\eta$ 只有 $\Sigma$ 内的频率。由角矩阵代数稿 (1)，对任意 $A\in\mathfrak A$ 作矩阵检验。该代数含 $G$ 的每个谱投影，所以在 $A$ 的右端乘 $C_0=-\lambda$ 的投影即可在 (2) 只留 $i=\lambda$。

写 $e_i=D_+ t_i$，$t_i=G^{-1}v_i$，$Cw=D_+ c$。以 $c_i$ 表 $c$ 在 $C_0=-i$ 上的投影。两端标签稿给
$$
         K C D_+u=D_+G^{-2}\bar u,\qquad
   P_\lambda K\eta
        =D_+G^{-2}\overline{c_{-\lambda}-x_\lambda t_{-\lambda}}.
$$
因此上面的矩阵检验就是
$$
      \langle c_{-\lambda}-x_\lambda t_{-\lambda},
                             G^2 A t_\lambda\rangle=0 .
$$
$\mathfrak A$ 含 $G^{\pm1}$，$D_+^*D_+=G$。于是以 $Q_{-\lambda}$ 表到
$D_+(U_\lambda\cap\ker(C_0-\lambda I))$ 的正交投影，有
$$
           Q_{-\lambda}(Cw-e)
                    =(x_\lambda-1)Q_{-\lambda} e,\qquad
           \|Q_{-\lambda} e\|^2
                    =\chi_\lambda p_{-\lambda}.                    \tag{3}
$$
$\ker(C_0-\lambda I)$ 对应的是 $B$ 的 $-\lambda$，没有把它换成同号。两个相反频率都可用 (3)。

## 一份范数与一个均值

令 $Q_*$ 为 (3) 对 $D_*$ 及其相反数的投影和。这些投影两两正交。对 $z=Cw-e$，
$$
                 \langle e,z\rangle=0,\qquad
            \|z\|^2=\sum_{\lambda>0} b_\lambda .
$$
这里用 $C e=e$ 和 $p_{-\lambda}=x_\lambda p_\lambda$。将 (3) 的两份贡献相加，得
$$
   \|Q_*e\|^2=p_*,\qquad \langle Q_* e,z\rangle=c_*,
       \qquad
   \|Q_*z\|^2=\sum_{\lambda\in D_*}
                 (x_\lambda+x_\lambda^{-1}-1)\chi_\lambda b_\lambda .
$$
若 $c_*>0$，第一式中的 $p_*$ 必小于一，因为余下部分还须支付内积 $-c_*$。由 Cauchy 不等式得 (1)。

(1) 是同一磁权中各频率和角代数的必要条件。没有把 $\rho$ 视作某一单切线上的独立标量谱，也没有证明真实磁权满足上面的两条充分条件。
