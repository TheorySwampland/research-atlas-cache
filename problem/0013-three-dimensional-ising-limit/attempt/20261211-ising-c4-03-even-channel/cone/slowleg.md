# 旧份的纵动量在空环单位也趋零

ising-max-03，Lacia。用[同时分腿 (1)–(3)](parallel.md)、[精确代表 (1)–(2)](common.md)和[近端预解 (2)](near.md)的候选输入。仍令 $Y=Lz=[Y_i]$，$C_i$ 为直接收缩。写
$$
        D_i=S_i^2 b_i,\qquad D'_i=S_i^2(b_{1,i}+b_{2,i}),
                            \qquad E_i=S_i^2 b_{o,i}.
$$
无须 $D_i,D'_i$ 谱紧。结论为
$$
   \boxed{\qquad
        \|\mathbf1_{E_i>\epsilon}Y_i\|\to_\omega0
                            \qquad(\epsilon>0).
         \qquad}                                                     \tag{1}
$$
此处 $b_{o,i}$ 是双中心均取出后的剩余份，(1) 未断言它在原列为真空。

## 截住两个新中心

取同时分腿稿的 $\gamma$，可令它在 $[-1,1]$ 等于一。令
$$
   G_i=S_i^2 \sum_{j=1,2}H_{\gamma((y-c_j)/(K S_i))},\qquad
   G'_i=S_i^2\sum_{j=1,2} H^{(j)}_{\gamma(y/(K S_i))}.
$$
对固定 $K\ge1$，两窗支撑最终分离，故
$$
       0\le D_i-G_i\le K^{-2}V_i,\qquad
       0\le D'_i-G'_i\le K^{-2}(Q_{1,i}+Q_{2,i}).                   \tag{2}
$$
同一侧各项强对易。$G_i$ 的宏观表达是两份固定横剖面 $\gamma(y'/K)$ 的全线荷之和，中心各自平移回零。这里还没有把 $G_i$ 当成紧性已知的近端荷。

取 $\eta>0$。分别给 $z_i,Y_i$ 作普通误差至多 $\eta$ 的两侧共同代表 $x_i,w_i$，左右制备各有一致原物理平移共轭导数，且
$$
         \|V_i x_i\|+\|(Q_{1,i}+Q_{2,i})w_i\|\le C_\eta .
$$
此处及下文上盖先在超滤大集使用。对输出只用两个新增份之和的谱紧，由同时分腿稿 (1)，在精确代表稿中把旧份的荷取零。两组波均可取独立于 $K$。

## 在位移上积分

取近端稿 (2) 的两向物理平移磨光收缩 $C_i^\delta$，任意 $T>0$。对 $|t|\le T$ 置
$$
         x_i(t)=e^{it D_i}x_i,\qquad
                         w_i(t)=e^{itD'_i}w_i .
$$
有
$$
  \lim_\omega\sup_{|t|\le T}
     |\langle G'_i w_i(t),C_i^\delta x_i(t)\rangle-
           \langle w_i(t),C_i^\delta G_i x_i(t)\rangle|=0 .          \tag{3}
$$
只需核对近端稿的证明。每份共轭的原物理平移导数仍有共同上盖，左右制备在各自宏观单位的纵余量不超过 $T+o(1)$。对任一固定纵窗长度 $N>2T+10$，中央应力由同时分腿稿 (2) 的直接收缩及其共同磨光精确交织。两侧纵尾用原证在每个中心分别把应力移到真空，负图估计仍是 $C_{\eta,\delta,K,T}(2^j N)^{-1/7}$，因为横窗相对本中心固定，且原 $a$ 没有换单位。先对每个指标以原物理能量图完成截断撤除，再对尾取上盖即可。此处只用有界宏观 $t$，不要求对应的位移群在超积中强连续。

对 $\langle w_i(t),C_i^\delta x_i(t)\rangle$ 微分，在差中应用 (2)–(3)。因 (2) 的上盖对所取各自的移位不变，故
$$
   \limsup_\omega\sup_{|t|\le T}
   |\langle w_i(t),C_i^\delta x_i(t)\rangle-
                 \langle w_i,C_i^\delta x_i\rangle|
                     \le T C'_\eta K^{-2} .                         \tag{4}
$$
$K$ 只在证明中出现。先送 $K\to\infty$。两槽的平移紧性一致于 $t$，因所有这些纵移与各自总平移对易。遂可送 $\delta\downarrow0$ 恢复 $C_i$，再令 $\eta\downarrow0$ 恢复 $z_i,Y_i$，不在大生成元的图中付这两份误差。

## 读出余相位

同时分腿稿 (3) 把 (4) 还原为
$$
     \lim_\omega\sup_{|t|\le T}
         |\langle Y_i,(e^{it E_i}-1)Y_i\rangle|=0 .
$$
一致性由该稿允许任意有界参数列。取实部在 $[0,1]$ 积分，乘子 $1-\sin E_i/E_i$ 在 $E_i>\epsilon$ 有严格正下界，得 (1)。因此在新增份均不动时，任何有界宏观纵移也固定旧份，允许把旧份的两个退楔制备各自平移到任意固定宏观纵余量以内。这最后一句只涉及制备向量的范数逼近。
