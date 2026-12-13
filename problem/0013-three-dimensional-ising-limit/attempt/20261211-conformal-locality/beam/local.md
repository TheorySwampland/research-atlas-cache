# 一枚磁波在反向窄带中的局域逼近判据

Lacia。固定三维最近邻、精确临界、单位耦合、无限体积零场自由态。$X$ 遍历题定实际磁切线，$K_X(1)=1$，$\sigma$ 为对数换单位作用。沿用[单窗刚性](rigid.md)及其候选上游，另用 02 [紧区域的模图 (2)][graph]、[真空位置矩 (2)][moment]、[全格距 (1) 及末段][family]。02 [光向展开 (2)][operator]可以处理半径固定的局域元，这里在**逼近端**允许半径为任意严格小于一次的幂。只用真空波的磁投影。

## 一次检验

取光坐标 $2du\,dv-dy^2$，动量 $a,b,k$，$2ab=k^2+M^2$。以 $A_X=Q_{+,X}=b(Y_+^2+\Lambda^2)$ 记光面 $u=0$ 的二次荷，$Y_+=i\partial_k$ 保持 $b$。$V_{c,X}=e^{icA_X}$，$\Pi_X$ 是物理单磁列的投影。取任意固定 $c>0$，实测试
$$
       f(u,v,y)=\rho(u)\gamma(v,y),\quad
       0\ne\rho\in C_c^\infty((-2,-1)),\quad
       \gamma\in C_c^\infty(\mathbb R^2),\quad\int\gamma=1 .
$$
以下始终是同一枚局域磁场 $\phi_X(f)$。置
$$
 \begin{gathered}
      P_{L,E}=\mathbf1_{\{a+L^2 b\le E\}},\qquad
      g_X(L)=\sqrt{K_X(L)},\\
      O_r=\{|u|<C_0,\ |v|<C_0 r^2,\ |y|<C_0r\},\qquad r\ge1 .
 \end{gathered}
$$
$C_0$ 固定足够大，使 $O_1$ 含 $f$ 以及下文 (6) 的支撑。$\mathcal M_X(O_r)$ 取增广网，$B_\circ=\max(\|B\Omega\|,\|B^*\Omega\|)$。不以算子范数代替这个量。任选固定 $0<\epsilon<1,\ p>0$，令 $r=L^{1-\epsilon}$，定义
$$
     d_X(L,E)=
     \inf_{\substack{B\in\mathcal M_X(O_r)\\B_\circ\le L^p}}
       \|P_{L,E}\Pi_X(V_{c,X}\phi_X(f)\Omega-B\Omega)\| .
$$
在上述输入下，
$$
   \boxed{\quad
    \text{完整 Comparator C}
       \quad\Longleftrightarrow\quad
     \forall E\ge1,\qquad
        \liminf_{L\to\infty}\sup_X
                        \frac{d_X(L,E)}{g_X(L)}=0 .
       \quad}                                                       \tag{1}
$$
右端可放宽为对一列无界 $E$ 成立，$L$ 的列及逼近元均可随 $E$ 选择。充分性并允许依 $X$ 选择逼近元。若 $Y$ 非固定，对 $X=\sigma_{-\log L}Y$ 有某个 $E,c_*>0$ 使**所有**充分大的 $L$ 上 $d_X(L,E)\ge c_* g_X(L)$。这里 $Y$ 是一条指定的实际切线，$X$ 可随 $L$ 改变。未给出 (1) 右端无条件所需的制备。

## 对原局域波的直接换元

从 $X$ 到 $Y=\sigma_{\log L}X$ 再作推进，使
$$
     a_X=a_Y,\qquad b_X=b_Y/L^2,\qquad k_X=k_Y/L,\qquad
     M_X=M_Y/L,\qquad A_X=A_Y .                                     \tag{2}
$$
令 $U_L$ 为该识别下从 $Y$ 送回 $X$ 的物理酉。最后一式因 $Y_{+,X},\Lambda_X$ 均为相应新变量的 $L$ 倍。$\Phi_X$ 变成 $g_X(L)\Phi_Y$，磁投影交织。下文省去新动量下标。取 $\chi=\widehat\rho$，相位为 $e^{iau}$。在普通范数中
$$
        \left\|\mathbf1_{\{b\le E\}}
       \left(g_X(L)^{-1}U_L^* V_{c,X}\phi_X(f)\Omega-
                          V_{c,Y}\chi(a)\Phi_Y\right)\right\|
                         \le C_{E,f}/L .                            \tag{3}
$$
确实原窗另带因子 $\widehat\gamma(b/L^2,k/L)$。因 $V_{c,Y}$ 与 $b$ 强对易，直接先去变换，$|1-\widehat\gamma|\lesssim b/L^2+|k|/L$，按刚性稿 (1) 的质量二幂积分，$|k|$ 由 $a$ 的快降支付。无需 $V_c$ 保持 $P_{L,E}$。

## 局域波有任意固定阶横导数

把 $B$ 先按 (2) 换到 $r$ 单位，则 $O_r$ 成为固定盒。写 $\xi_r=U_r^*B\Omega$。取一枚光滑实紧时间卷积核，变换为 $\omega$，$|\omega|$ 在 $[0,E+2]$ 上有正下盖，令
$$
                w_r=\omega((a_r+b_r)/\sqrt2)\xi_r .
$$
在 $a_r$ 保持不动的标架，$Y_-=i\partial_{k_r}$。由 02 真空位置矩 (2) 的证明，对任意整数 $j\ge0$ 及正紧 $a$ 间隔 $I$ 有
$$
       \|\mathbf1_I(a_r)\mathbf1_{b_r\le E+1}\partial_{k_r}^j\Pi_r w_r\|
                                        \le C_{I,j,E} B_\circ .     \tag{4}
$$
这里需要该证明的模图部分，不用其后光谱细带的偶扇区改善。具体可先以固定时空平移把加厚盒放在固定切楔内。用切楔与相切盘的模比较，任意阶实时间卷积给相应二次荷在 $w_r$ 上的谱尾 $C_n R^{-n}B_\circ$，根据 [紧区域模图 (2)][graph] 费用只取 $B_\circ$，且没有翻号限制。换成所需轴，二次荷是常数倍 $a_r(Y_-^2+\Lambda_-^2)$，故 $a_r\in I$ 上的 $Y_-^j$ 有普通上盖。$Y_-$ 与磁投影对易。若为放进切楔作过固定平移，撤回时在输出磁列上微分平移相位，$k_r$ 的幂可先在 $a_r\in I,\ b_r\le E+2$ 的稍大段上支付。因而严格只需 (4) 在 $b_r\le E+1$ 上的局部版本，下文也只用此版本。

最后从 $r$ 换到 $L$，$\sigma=r/L$，$a_r=a,\ k_r=\sigma k,\ b_r=\sigma^2 b$。对 $I$ 以及 $m$ 的固定正紧带 $J$、任意固定紧 $k$ 段 $K$，当 $L$ 充分大且 $I\subset(0,E)$ 时，$\omega((a+\sigma^2b)/\sqrt2)$ 的逆在该盒上有共同上盖，各 $j$ 阶 $k$ 导数至多 $C_j\sigma^j$。由 (4)，
$$
  \left\|\partial_k^j
    \left(g_X(L)^{-1}U_L^*\Pi_X B\Omega\right)\right\|_{I\times J\times K}
       \le C_{I,J,K,j,E}\,L^{\beta+p-j\epsilon}.                    \tag{5}
$$
范数是新单位的普通质量、外动量二次范数，导数在限制到盒内之前求。固定 $a$ 的磁标架没有随 $k$ 变化的内部旋转，测度倍率由酉自动抵消。用 $g_X(L)^{-1}\lesssim L^\beta$ 即得。

## 排除逼近与固定时构造

设某条 $Y$ 未固定。对任一整数 $j>(\beta+p)/\epsilon$，[刚性判据](rigid.md#判据)给一个正紧 $a,m$ 盒、一段紧 $k$ 区间和一份内部光滑 $k$ 测试，能检测 $\partial_k^j\Pi_Y V_{c,Y}\chi(a)\Phi_Y$ 非零。把 $E$ 取大到共同盒紧含在 $a+b<E$ 内；先选 $j$ 再定 $E$。取 $X=\sigma_{-\log L}Y$。由 (3) 原波在该固定测试上的导数配对趋于非零，由 (5) 所有允许的局域元在同一读数上一致趋零。分部给 $d_X(L,E)$ 的正下盖。这证明充分性，逐条固定以后按 02 全格距稿排除慢漂移、恢复归一化的任意格距全律。

反过来若完整 C 成立则每条切线固定。在 $X$ 上取 $d_X^{\rm mag}$ 为磁维数，$\alpha(u)=u/(1-2cu)$，试用
$$
       f_{c,X}(u',v,y)=\rho(u)(1-2cu)^{-d_X^{\rm mag}}
                 \frac{du}{du'}\gamma(v,y),\qquad u'=\alpha(u) .
                                                                    \tag{6}
$$
支撑及固定阶半范数共同有界。由刚性稿 (7) 和 (3)，$\phi_X(f_{c,X})\Omega$ 在 (1) 所用范数上有 $O_E(g_X(L)/L)$ 误差。真实单位小盒磁窗的真空范数一致有界，取自伴谱截断后在普通范数逼近至 $o(g_X(L))$ 即可，截断算子满足 $B_\circ\le L^p$ 于充分大 $L$。故 (1) 右端实际有极限零。

[graph]: ../../20261211-ising-c4-02-entropy/domain.md
[moment]: ../../20261211-ising-c4-02-entropy/vertex/massline.md
[family]: ../../20261211-ising-c4-02-entropy/glancing/family.md
[operator]: ../../20261211-ising-c4-02-entropy/beam/operator.md
