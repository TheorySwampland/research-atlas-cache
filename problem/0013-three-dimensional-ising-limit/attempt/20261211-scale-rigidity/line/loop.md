# 硬线的端点函数和无端点的闭曲线读数

采用[配平切口 (1)–(5)](balance.md)及其候选前提，另引用 t16x [单线压强与端部费 (1)–(6)][end]。对实际切线 $X$ 的直线记
$$
      \ell_X([0,L],b)=- L P_X(b)-B_b(L),
$$
$P_X$ 为[压强稿 (1)](pressure.md)的正数，$B_b(L)$ 为 t16x 的 $B_X(b,L)$。本页 $b\to+\infty$ 只在已取得的连续切线上作，不随原格宽度同步变化。

## 端点函数

对所有 $L>0$ 有
$$
   A_X(L)=\lim_{b\to\infty}[B_b(L)-B_b(1)],\qquad
   \boxed{\quad A_X(1)=0,\qquad c\le L A_X'(L)\le C .\quad}        \tag{1}
$$
$e^{-A_X(L)}$ 在正半轴完全单调，$A_X$ 实解析、非减且凹。它在实际切线紧集上连续，长度在正紧集时也联合连续，包括任意有限阶的长度导数。

证明时固定 $a>0$，令 $J_b(L,a)=B_b(aL)-B_b(L)$。由[端部费 (2)][end]，
$$
                      |J_b(L,a)|\le C|\log a| .
$$
对每个 $L,a$，
$$
   2J_b(L,a)-J_b(2L,a)
     =-2\ell_X([0,aL],b)+2\ell_X([0,L],b)
                 +\ell_X([0,2aL],b)-\ell_X([0,2L],b) .
$$
正负各三条独立直段，两侧总长相等。按[配平 (4)](balance.md)，有连续的强场极限。由望远镜公式
$$
       J_b(L,a)=\sum_{j\ge0}2^{-j-1}
                 [2J_b(2^j L,a)-J_b(2^{j+1}L,a)]
$$
及几何尾界，$J_b(L,a)$ 也有连续极限。取 $L=1$ 即得 (1) 的存在性。由[端部费 (2)][end]，在任意正紧区间内 $b$ 足够大后 $c/L\le B_b'(L)\le C/L$，给出极限的相应割线界与连续性。

$e^{-B_b(L)}$ 是正测度的 Laplace 变换，见[谱底识别](pressure.md)，故其除以 $e^{-B_b(1)}$ 后的极限完全单调。更具体地，对 $\Re L\ge\delta>0$，复变换的模至多 $e^{B_b(1)-B_b(\delta)}$，在 $b$ 与归一切线之间一致。正规族和正轴唯一性给出极限在右半平面的解析性与局部导数的一致收敛。对 $X$ 的连续性和长度导数联合连续性用同一上盖，先对固定正实 $L$ 作切线极限即可。取对数得 (1)，凹性由 Laplace 变换的对数凸性。

续稿[端点 (1)](endpoint.md)将 $-A_X^{\prime\prime}$ 对应到 t16v 原格硬化后二阶差分的极限核。

## 闭合曲线

对任一光滑简单闭合平面曲线 $\gamma$，长度 $L$，有
$$
    \boxed{\quad
          \mathcal F_X(\gamma)=
             \lim_{b\to\infty}\big[\ell_X(\gamma,b)+L P_X(b)\big]
                         \ \text{存在且有限}.\quad}                  \tag{2}
$$
前述[配分 (1)](balance.md)按同一条无限直线作自项扣除，无额外端点常数。事实上
$$
 \begin{aligned}
   \ell_X(\gamma,b)+L P_X(b)
        &=\ell_X(\gamma,b)+\ell_X([0,L],b)-\ell_X([0,2L],b)\\
        &\qquad -J_b(L,2).
 \end{aligned}
$$
首行正负两套各有两个端点，总长度均为 $2L$，按[配平 (4)](balance.md)足够。第二行用 (1)。特别 $\mathcal F$ 对实际切线连续，对每个固定形状一致有界。有限条互离闭曲线的并同样成立；其 $\mathcal F$ 与单独各条的和之差是它们的硬钉相互作用。

开弧 $\gamma$ 则可定义
$$
    \mathcal E_X(\gamma)=
       \lim_{b\to\infty}[\ell_X(\gamma,b)+L P_X(b)+B_b(1)] .
                                                                    \tag{3}
$$
同长直段作比较即得，特别 $\mathcal E_X([0,L])=-A_X(L)$。若一套系统恰有 $k$ 条开弧，$B_b(1)$ 的系数取 $k$，其余同理。依[配平稿的软硬比较](balance.md)，(2)–(3) 都只需正距离分离的有限硬弧相互作用和极限运算。

## 精确换元

对 $X'=c X(\lambda\,\cdot)$，$c,\lambda>0$，
$$
 \boxed{\begin{aligned}
    A_{X'}(L)&=A_X(\lambda L)-A_X(\lambda),\\
    \mathcal F_{X'}(\gamma)&=\mathcal F_X(\lambda\gamma),\\
    \mathcal E_{X'}(\gamma)&=\mathcal E_X(\lambda\gamma)+A_X(\lambda)
                                         &&(\text{单条开弧}).
 \end{aligned}}                                                     \tag{4}
$$
这是 $\ell_{X'}(\gamma,b)=\ell_X(\lambda\gamma,cb/\lambda)$ 以及 $P_{X'}(b)=\lambda P_X(cb/\lambda)$，直接用定义 (1)–(3)。特别地上述量不依赖磁场单位。沿尺度协变切线必有 $A_X(L)=d_X\log L$、$d_X>0$，每枚闭曲线的值都与长度无关。还未说明 $d_X$ 与体磁维数的关系。

对一段直线等弧长弯成整圆 $\Gamma_L$，在[弯曲比较 (1)](bend.md)取密度一，$\lambda=b^2$，有
$$
                 C(b^2)-B_b(L)\longrightarrow\mathcal F_X(\Gamma_L).
                                                                    \tag{5}
$$
这说明[整圆的对数上盖 (4)](force.md)确有对数主部，且只需扣原来直段端费一次。对同长的开弧之间，$C(b^2)$ 自身已有极限。两种情形须分开。

## 仍缺少的符号

对任一固定形状 $\gamma$，$\mathcal F_X(\gamma)$ 是实际切线紧集上的有界连续读数。若能证明 $r\mapsto\mathcal F_X(r\gamma)$ 对全体切线同向单调，并能从恒值族推出尺度律，就可以尝试接入固定点选择。本页没有这个伸缩不等式。[弯曲 (2)](bend.md)比较的是相同弧长、弦长缩短的运动，直接整体伸缩不能套用。

[end]: ../../20261211-ising-kac-fold/filament/pressure.md
