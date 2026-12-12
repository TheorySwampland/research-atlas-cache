# 共同的一阶读数可积时，两场中心都不能再加正量

Lacia，ising-max-09。候选。接[孔心损失 (1)–(3)](retain.md)、[磁荷分式 (2)–(3)](fraction.md)、[变分 (1)–(2)](variation.md)（22b592ae）、[相同内表 (1)](interior.md)（7aa77c7b）、[外区 (3)](basin.md)（89116029）。另用 01 [删根 (4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）。以下只考查同一份原测度的两种响应。

## 结论

沿用孔心损失稿的单位、截断和补偿方向 $b$。沿变分稿允许的一列同心盒 $Q_D\uparrow\mathbb R^3$ 定义
$$
  c(m)=\lim_{D\to\infty} c(m_D),\qquad
  c(m_D)=\lim_{L\to\infty}
            \frac{D_{m_D}J_U(m_L)}{D_b J_U(m_L)}
                      \qquad(U=Z,W).
$$
$D$ 取零边界半径，若网宽正则选整格并，中心可预先平移到网角点。内层极限两场相同，外层单调，允许无穷。若
$$
        c(m)<\infty ,
$$
则
$$
    \boxed{\qquad Q_Z=Q_Z^*,\qquad Q_W=Q_W^*,\qquad
           F_Z(m+s b)>1,\quad F_W(m+s b)>1\quad(s>0).
           \qquad}                                                  \tag{1}
$$
此处仍允许任一固定外尾自身的首倒根为一。没有断言 $c(m)=\infty$ 时中心一定能再加量。

## 若孔心有损失

固定一场 $U$，略去下标，记 $H(D)=D_bJ(m_D)$，$M_D=m(Q_D)$。若 $Q<Q^*$，则对某个 $\epsilon>0$，所有充分大而固定 $D$ 及其后充分大 $n$，$f_n|_{Q_D}+2\epsilon b_n$ 仍在根前。按孔心损失稿最后一节，$\epsilon$ 可取任意充分小固定值。对 $h_n,k_{n,D}=k_n|_{Q_D}$ 用磁荷分式 (2)。正向增加 $\epsilon b_n$ 后分式至多一，变化至少 $c\epsilon$，用初值的正导数下盖及统一复邻域。因此 $1-P_{k_{n,D}}(h_n)\ge c\epsilon$。由分式的定义和方向导数得
$$
 \begin{aligned}
    D_{b_n}J(f_n|_{Q_D})
       &=h_o(k_{n,D})\,\frac{D_{b_n}P_{k_{n,D}}(h_n)}
                                    {(1-P_{k_{n,D}}(h_n))^2}
          \lesssim h_o(k_{n,D})\\
       &\le 1+q_o(k_{n,D})J(k_{n,D})\lesssim 1+J(k_{n,D}) .
 \end{aligned}
$$
第一行的导数上盖由分式 (2)。最后用删根的 $\Gamma\le G+q q$ 取远标。外区 (3) 还给 $J(k_{n,D})\lesssim g(D)^{-2}$。每个固定 $D$ 先按变分稿传递，故
$$
   H(D)\lesssim J(m_D),\qquad H(D)\lesssim g(D)^{-2} .
                                                                    \tag{2}
$$
第一式使用 $M_D$ 有固定正下盖，常数允许读当前极限源及 $\epsilon$。

## 可积性与磁荷一次项

取固定充分大的 $A$。任意充分大的允许半径 $D$，取允许半径 $D'\in[AD,2AD]$。对非负 $u=m_D$ 或 $m_D-m_R$，其中 $R<D$ 亦为允许半径，
$$
            D_u J(m_{D'})\le 2 c(u) H(D') .                        \tag{3}
$$
在同一原格上比较两截断 $D',L>D'$，对 $u,b$ 的各点用相同内表 (1) 再积分，$A$ 大使相对误差落在两倍内。先在每个固定 $L,D'$ 传递系数和导数，再送 $L\to\infty$。整格切面或稍缩的盒引起的误差按变分稿的边层步骤处理。特别这个比较没有读 $D'$ 处的余量。

从充分大允许半径起逐次取 $D'$。$H$ 正且非减，由 (2) 至多按固定幂增长，故有无穷多步 $H(D')\le C_A H(D)$。沿这些步，由 (3) 得
$$
       M_D-M_R\le D_{m_D-m_R}J(m_{D'})
                           \le C c(m_D-m_R)H(D).
$$
若 $c(m)<\infty$，先固定 $R$，$M_D\to\infty$，再用可积性送 $R\to\infty$，即 $M_D/H(D)\to0$。另一方面，单腿正分式和 Cauchy 给
$$
    \frac{J(m_D)^2}{M_D}
           \le D_{m_D}J(m_D)
           \le D_{m_D}J(m_{D'})
           \le 2c(m) H(D')
           \lesssim H(D) .
$$
与 (2) 合用得 $H(D)\lesssim M_D$，矛盾。故两场都无孔心损失，按孔心损失 (2) 得 (1)。
